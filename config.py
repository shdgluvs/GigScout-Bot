import os
from enum import StrEnum

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден!")


def custom_emoji(emoji_id: str, fallback: str) -> str:
    return f'<tg-emoji emoji-id="{emoji_id}">{fallback}</tg-emoji>'


class Icons(StrEnum):
    DECORATE = custom_emoji("5814159436901520609", "🐰")


class Buttons(StrEnum):
    PROFILE = "Мой профиль"
    KEYWORDS = "Ключевые слова"
    STOPWORDS = "Стоп-слова"
