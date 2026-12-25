from aiogram.types import ReplyKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from config import Buttons


def general_buttons() -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()

    builder.button(text=Buttons.PROFILE)
    builder.button(text=Buttons.KEYWORDS)
    builder.button(text=Buttons.STOPWORDS)
    builder.adjust(3)

    return builder.as_markup(resize_keyboard=True)
