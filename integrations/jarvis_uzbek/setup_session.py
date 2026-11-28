"""Create a Telegram StringSession locally for secure cloud configuration.

Run this on your own trusted computer. Never paste the resulting session string
into chat or commit it to GitHub. It grants access to your Telegram account.
"""
import asyncio
import os
from telethon import TelegramClient
from telethon.sessions import StringSession


async def main() -> None:
    api_id = os.getenv("TG_API_ID", "").strip()
    api_hash = os.getenv("TG_API_HASH", "").strip()
    if not api_id or not api_hash:
        raise SystemExit("Set TG_API_ID and TG_API_HASH in your local terminal environment first.")

    client = TelegramClient(StringSession(), int(api_id), api_hash)
    await client.start()
    me = await client.get_me()
    session = client.session.save()
    print("\nLogin succeeded for Telegram account ID:", me.id)
    print("\nIMPORTANT: the following StringSession is a password-equivalent secret.")
    print("Copy it directly into your hosting provider's TG_SESSION_STRING secret field.")
    print("Do not send it to anyone, paste it into chat, or commit it to GitHub.\n")
    print(session)
    await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
