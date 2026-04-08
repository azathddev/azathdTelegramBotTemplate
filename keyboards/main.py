from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def main_menu() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Profile", callback_data="profile")],
        [InlineKeyboardButton(text="Settings", callback_data="settings")]
    ])
    return keyboard
