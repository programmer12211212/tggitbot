import asyncio
from aiogram import Bot, Dispatcher

import start_handler
import takrorlanuvchi_handler

bot = Bot("7850702973:AAGwN-377gpuIgDjFWbrTwyM6w57sO5GqhA")
dp = Dispatcher()

dp.include_router(start_handler.router)
dp.include_router(takrorlanuvchi_handler.router)


async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
