import asyncio
import logging
import os
import sys

from aiogram import Bot, Dispatcher

from erudit.handlers.start import router


async def run(token: str) -> None:
    dispatcher = Dispatcher()
    dispatcher.include_router(router)
    async with Bot(token) as bot:
        await dispatcher.start_polling(bot)


def main() -> None:
    token = os.environ.get("BOT_TOKEN")
    if not token:
        sys.exit("BOT_TOKEN is not set. Copy .env.example to .env and put the token there.")
    logging.basicConfig(level=logging.INFO)
    asyncio.run(run(token))


if __name__ == "__main__":
    main()
