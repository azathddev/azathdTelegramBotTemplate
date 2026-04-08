from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from states.user import UserProfile

router = Router()

@router.message(F.text, UserProfile.name)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("What's your age?")
    await state.set_state(UserProfile.age)

@router.message(F.text, UserProfile.age)
async def process_age(message: Message, state: FSMContext):
    await state.update_data(age=message.text)
    data = await state.get_data()
    await message.answer(f"Profile: {data['name']}, {data['age']}")
    await state.clear()
