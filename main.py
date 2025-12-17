import asyncio

from aiogram import Bot, Dispatcher

from config import bot_token
from handler.start import router as start_router
from handler.movie import router as movie_router

async def main():
    bot = Bot(token=bot_token)
    dp = Dispatcher()

    dp.include_router(start_router)
    dp.include_router(movie_router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
 