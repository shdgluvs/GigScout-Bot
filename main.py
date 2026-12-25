import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import BotCommand, MenuButtonDefault

from config import BOT_TOKEN
from handlers.common import router as common_router

logger = logging.getLogger(__name__)
dp = Dispatcher()


def configure_logging(level=logging.INFO) -> None:
    logging.basicConfig(
        level=level,
        datefmt="%Y-%m-%d %H:%M:%S",
        format=(
            "[%(asctime)s.%(msecs)03d] "
            "%(module)s:%(lineno)d %(levelname)-8s - %(message)s"
        ),
    )


async def on_startup(bot: Bot) -> None:
    await bot.set_chat_menu_button(menu_button=MenuButtonDefault())
    await bot.set_my_commands(
        [BotCommand(command="start", description="Начать работу")],
    )


async def main() -> None:
    configure_logging()
    dp.startup.register(on_startup)

    dp.include_router(common_router)

    async with Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    ) as bot:
        await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
