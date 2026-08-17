import os
import asyncio
from flask import Flask
from threading import Thread
from telethon import TelegramClient, events

# ----------------- WEB SERVER SET UP FOR RENDER -----------------
app = Flask('')

@app.route('/')
def home():
    return "Telethon Forwarder Bot is Running!"

def run():
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))

def keep_alive():
    t = Thread(target=run)
    t.start()
# ----------------------------------------------------------------

api_id = 31066445
api_hash = '21a6ededcd1b3e1c8ad187992e05b187'
bot_token = '8502427247:AAE6bnrHtfYlYk3b4aWPndXvgkTIeRTvHTc'

SOURCE_CHANNEL = '@CryptoNexusbd1'
TARGET_CHANNELS = ['@cryptohunter34']

message_map = {}

# Telethon Client Initialization
client = TelegramClient('bot_session', api_id, api_hash)

@client.on(events.NewMessage(chats=SOURCE_CHANNEL))
async def forward_clean(event):
    reply_to_id = None
    if event.reply_to_msg_id:
        reply_to_id = message_map.get(event.reply_to_msg_id)

    for channel in TARGET_CHANNELS:
        try:
            sent_msg = await client.send_message(channel, event.message, reply_to=reply_to_id)
            message_map[event.id] = sent_msg.id
            print(f"✅ পোস্ট পাঠানো হয়েছে: {channel}")
        except Exception as e:
            print(f"❌ এরর: {e}")

async def main():
    print("🤖 রিপ্লাই সাপোর্টসহ Telethon বট চালু হচ্ছে...")
    await client.start(bot_token=bot_token)
    await client.run_until_disconnected()

if __name__ == '__main__':
    keep_alive()  # Flask সার্ভার চালু করবে
    asyncio.run(main())  # Telethon বট রান করবে