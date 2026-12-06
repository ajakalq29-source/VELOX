
import os
import requests

from sources import get_listings
from validator import validate_prices

TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = os.getenv("CHANNEL_ID")


def send_message(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    response = requests.post(
        url,
        data={
            "chat_id": CHANNEL,
            "text": message,
            "parse_mode": "HTML"
        },
        timeout=30
    )

    response.raise_for_status()


def main():
    if not TOKEN or not CHANNEL:
        raise ValueError("Telegram settings are missing")

    listings = get_listings()
    prices = validate_prices(listings)

    if not prices:
        print("No verified prices. Nothing published.")
        return

    message = "🏍 VELOX | قیمت موتورهای صفر کیلومتر\n\n"

    for item in prices:
        message += (
            f"🔹 {item['model']}\n"
            f"📅 سال: {item['year']}\n"
            f"💰 قیمت مرجع: {item['price']:,} تومان\n"
            f"📉 کمترین: {item['minimum']:,} تومان\n"
            f"📈 بیشترین: {item['maximum']:,} تومان\n"
            f"📊 تعداد آگهی معتبر: {item['count']}\n\n"
        )

    message += "⏱ بروزرسانی VELOX"

    send_message(message)
    print("Report sent successfully!")


if __name__ == "__main__":
    main()
