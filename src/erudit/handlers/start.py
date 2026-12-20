from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from erudit.core.greeting import greeting

router = Router()


@router.message(CommandStart())
async def start(message: Message) -> None:
    name = message.from_user.first_name if message.from_user else "друг"
    await message.answer(greeting(name), parse_mode=None)
