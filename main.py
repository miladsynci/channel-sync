import os
import asyncio
import aiohttp

from telethon import TelegramClient
from telethon.sessions import StringSession
from dotenv import load_dotenv

load_dotenv()

CHANNEL = "miladmardaniir"

async def check_api(http, name, url):
    try:
        async with http.post(url) as response:
            data = await response.json()
            if data.get("ok"):
                print(name + ": Connected", flush=True)
            else:
                print(name + ": API rejected request", flush=True)
    except Exception:
        print(name + ": Connection failed", flush=True)

async def main():
    required = [
        "TG_API_ID",
        "TG_API_HASH",
        "TG_SESSION",
        "BALE_TOKEN",
        "EITAA_TOKEN"
    ]

    missing = [key for key in required if not os.getenv(key)]

    if missing:
        print("Missing settings: " + ", ".join(missing))
        return

    client = TelegramClient(
        StringSession(os.environ["TG_SESSION"]),
        int(os.environ["TG_API_ID"]),
        os.environ["TG_API_HASH"]
    )

    await client.connect()

    try:
        if not await client.is_user_authorized():
            print("Telegram authorization required")
            return

        channel = await client.get_entity(CHANNEL)
        history = await client.get_messages(channel, limit=1)

        print("Telegram: Connected", flush=True)
        print("Channel: " + CHANNEL, flush=True)
        print("History accessible: " + str(bool(history)))

        async with aiohttp.ClientSession() as http:
            await check_api(
                http,
                "Bale",
                "https://tapi.bale.ai/bot"
                + os.environ["BALE_TOKEN"]
                + "/getMe"
            )

            await check_api(
                http,
                "Eitaa",
                "https://eitaayar.ir/api/"
                + os.environ["EITAA_TOKEN"]
                + "/getMe"
            )

    finally:
        await client.disconnect()

if __name__ == "__main__":
    asyncio.run(main())
