import asyncio
from telegram import Bot

TOKEN = "8207206257:AAHA0wgJY8j6MEbI6Dhi7V345N84Jj4OtgI"
CHAT_ID = 6517706767

async def main():
    bot = Bot(token=TOKEN)
    try:
        await bot.send_message(chat_id=CHAT_ID, text="🔥 Trading Bot Connected Successfully!")
        print("✅ Message sent successfully!")
    except Exception as e:
        print("❌ Error:", e)

if __name__ == "__main__":
    asyncio.run(main())