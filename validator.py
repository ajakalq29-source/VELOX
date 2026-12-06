
from collections import defaultdict
from statistics import median
from datetime import datetime, timezone, timedelta
from urllib.parse import urlparse


def validate_prices(listings):
    groups = defaultdict(list)
    seen = set()

    for item in listings:
        try:
            model = str(item["model"]).strip()
            year = str(item["year"])
            price = int(item["price_toman"])
            url = str(item["url"])
            source = str(item["source"])
            listing_id = str(item["listing_id"])

            date = datetime.fromisoformat(
                item["timestamp"].replace("Z", "+00:00")
            )

            if date.tzinfo is None:
                continue

            if not model or not year:
                continue

            if urlparse(url).scheme not in ("http", "https"):
                continue

            if not listing_id or not source:
                continue

            if price < 10_000_000:
                continue

            if item.get("zero_km") is not True:
                continue

            if datetime.now(timezone.utc) - date > timedelta(days=14):
                continue

            key = (source, listing_id)

            if key in seen:
                continue

            seen.add(key)
            groups[(model, year)].append(price)

        except (KeyError, ValueError, TypeError):
            continue

    results = []

    for (model, year), prices in groups.items():
        if len(prices) < 10:
            continue

        center = median(prices)
        deviations = [abs(p - center) for p in prices]
        mad = median(deviations)

        if mad:
            valid = [
                p for p in prices
                if abs(p - center) / (1.4826 * mad) <= 3.5
            ]
        else:
            valid = [p for p in prices if p == center]

        if len(valid) < 10:
            continue

        results.append({
            "model": model,
            "year": year,
            "price": int(median(valid)),
            "minimum": min(valid),
            "maximum": max(valid),
            "count": len(valid)
        })

    return results
