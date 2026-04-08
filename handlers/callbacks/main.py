from aiogram import Router
from aiogram.types import CallbackQuery

router = Router()

@router.callback_query()
async def callback_handler(callback: CallbackQuery):
    await callback.answer("Callback received!")
