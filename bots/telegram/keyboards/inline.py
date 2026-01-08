from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

def main_keyboard(prefix: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="✅ Приду", callback_data=f"{prefix}:coming")
    builder.button(text="❌ Занят", callback_data=f"{prefix}:busy")
    builder.adjust(2)
    return builder.as_markup()

