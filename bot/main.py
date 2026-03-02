import asyncio
from aiogram import Bot, Dispatcher
from bot.config import Config
from bot.handlers import register_handlers

async def main():
    bot = Bot(token=Config.BOT_TOKEN)
    dp = Dispatcher()

    register_handlers(dp)
    print("Bot started.")

    bot_task = asyncio.create_task(dp.start_polling(bot))

    await asyncio.gather(bot_task)
    print("Bot stopped.")

if __name__ == "__main__":
    asyncio.run(main())


