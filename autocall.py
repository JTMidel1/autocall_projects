# autocall.py
from telethon import TelegramClient
import telethon
import asyncio
from datetime import datetime
import pytz
import random
import os

# 🔑 Your Telegram credentials (better stored as environment variables)
api_id = int(os.getenv("API_ID", 26355329))
api_hash = os.getenv("API_HASH", "f4f4ae783f8ee25e84df74e3bb739c8a")
phone = os.getenv("PHONE", "+2349066202925")
group_id = int(os.getenv("GROUP_ID", -4950071609))

# Timezone (default = Africa/Lagos)
timezone = pytz.timezone("Africa/Lagos")
client = TelegramClient("userbot_session", api_id, api_hash)

async def start_voice_chat():
    try:
        entity = await client.get_entity(group_id)
        await client(telethon.tl.functions.phone.CreateGroupCallRequest(
            peer=entity,
            random_id=random.randint(10000, 9999999)
        ))
        print("✅ Voice chat started successfully.")
    except Exception as e:
        print("❌ Error starting call:", e)

async def scheduler(hour=9, minute=0):
    while True:
        now = datetime.now(timezone)
        if now.hour == hour and now.minute == minute:
            await start_voice_chat()
            await asyncio.sleep(60)  # prevent duplicate in same minute
        await asyncio.sleep(20)

def run_bot(hour=9, minute=0):
    with client:
        client.loop.run_until_complete(client.start(phone=phone))
        client.loop.run_until_complete(scheduler(hour, minute))
