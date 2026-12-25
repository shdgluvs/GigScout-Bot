import html

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import LinkPreviewOptions, Message

from config import Icons
from keyboards.reply import general_buttons

router = Router(name=__name__)


@router.message(CommandStart())
async def start_command(message: Message) -> None:
    await message.answer(
        text=(
            f"{Icons.DECORATE} Приветствую Вас, "
            f"<b>{html.escape(message.from_user.full_name)}</b>!\n"
            '<b>GigScout</b> — бот для отслеживания биржи на <a href="https://kwork.ru">Kwork</a>.\n'
            "<blockquote>"
            "1. Выберите ключевые и стоп слова для фильтрации, чтобы получать только "
            "подходящие проекты.\n"
            "2. Когда придёт уведомление, откройте заказ и при желании "
            "сгенерируйте отклик с помощью AI.\n"
            "3. Чтобы нейросеть составила точный текст, заранее заполните информацию "
            "о себе или укажите ссылку на профиль Kwork.\n"
            "</blockquote>"
        ),
        reply_markup=general_buttons(),
        link_preview_options=LinkPreviewOptions(is_disabled=True),
    )
