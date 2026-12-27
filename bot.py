import asyncio
import os

from aiogram import Bot, Dispatcher, Router
from aiogram.filters import CommandStart
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    InlineQuery,
    InlineQueryResultArticle,
    InputTextMessageContent,
    Message,
    WebAppInfo,
)

BOT_TOKEN = os.environ["BOT_TOKEN"]
WEBAPP_URL = "https://fartom1.github.io/"
MINIAPP_URL = "https://t.me/mauvi2_bot/heart"

router = Router()


def webapp_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Открыть сердце",
                    web_app=WebAppInfo(url=WEBAPP_URL),
                )
            ]
        ]
    )


def inline_url_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Открыть сердце",
                    url=MINIAPP_URL,
                )
            ]
        ]
    )


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        "Нажми кнопку, чтобы запустить:",
        reply_markup=webapp_keyboard(),
    )


@router.inline_query()
async def inline_heart(query: InlineQuery) -> None:
    result = InlineQueryResultArticle(
        id="heart-webapp",
        title="Неоновое сердце (Mini App)",
        description="Отправить сообщение с кнопкой запуска",
        input_message_content=InputTextMessageContent(
            message_text="Нажми кнопку ниже, чтобы открыть анимацию:"
        ),
        reply_markup=inline_url_keyboard(),
    )
    await query.answer([result], cache_time=1, is_personal=True)


async def main() -> None:
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
