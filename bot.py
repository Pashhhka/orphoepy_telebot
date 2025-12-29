import asyncio

from aiogram import Bot, Dispatcher
from orphoepy.handlers.simple_handlers import router
from aiogr_git.less1 import BOT_TOKEN


async def main():
    bot = Bot(token = "7524452286:AAGEgsvzH14iZcHi6gN4sCfK2XydTHuQ0v0")
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
