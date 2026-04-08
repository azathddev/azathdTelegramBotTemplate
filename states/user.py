from aiogram.fsm.state import State, StatesGroup

class UserProfile(StatesGroup):
    profile = State()
    name = State()
    age = State()
