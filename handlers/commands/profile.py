from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

@router.message(Command("profile"))
async def cmd_profile(message: Message):
    await message.answer("Your profile command here.")
