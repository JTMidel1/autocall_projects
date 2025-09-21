from telethon import TelegramClient
import telethon
import asyncio
from datetime import datetime
import pytz
import os

# 🔑 Environment variables (set these in Render dashboard)
api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")
phone = os.getenv("PHONE")
group_id = int(os.getenv("GROUP_ID"))

# 🌍 Timezone
timezone = pytz.timezone("Africa/Lagos")

# ⏱️ Test mode flag (set in Render: TEST_MODE=true)
TEST_MODE = os.getenv("TEST_MODE", "false").lower() == "true"

client = TelegramClient("userbot_session", api_id, api_hash)

async def start_voice_chat():
    try:
        await client(telethon.tl.functions.phone.CreateGroupCallRequest(
            peer=group_id,
            random_id=client.rnd_id()
        ))
        print("✅ Voice chat started successfully.")
    except Exception as e:
        print("❌ Error starting call:", e)

async def scheduler():
    while True:
        now = datetime.now(timezone)

        if TEST_MODE:
            # 🔁 Trigger every 30 minutes
            if now.minute in [0, 30] and now.second == 0:
                print(f"⏰ Test trigger at {now.strftime('%H:%M:%S')}")
                await start_voice_chat()
                await asyncio.sleep(60)  # wait 1 min to avoid duplicates
        else:
            # 🕑 Real schedule: 2:00 AM
            if now.hour == 2 and now.minute == 0:
                print(f"⏰ Scheduled trigger at {now.strftime('%H:%M:%S')}")
                await start_voice_chat()
                await asyncio.sleep(60)
        
        await asyncio.sleep(5)

async def main():
    await client.start(phone=phone)
    print("🚀 Worker is running... (Test mode:" , TEST_MODE, ")")
    await scheduler()

with client:
    client.loop.run_until_complete(main())
