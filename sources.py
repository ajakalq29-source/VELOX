
import os
import requests

def get_listings():
    feeds = os.getenv("PRICE_FEEDS", "")
    all_listings = []

    for url in feeds.split(","):
        url = url.strip()

        if not url:
            continue

        try:
            response = requests.get(url, timeout=20)
            response.raise_for_status()

            data = response.json()

            if isinstance(data, dict):
                listings = data.get("listings", [])
            else:
                listings = data

            if isinstance(listings, list):
                all_listings.extend(listings)

        except Exception as error:
            print("Source error:", error)

    return all_listings
  
