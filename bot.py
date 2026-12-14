import asyncio
import os
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
    WebAppInfo,
)

BOT_TOKEN = os.getenv("BOT_TOKEN", "")
MINI_APP_URL = "https://murodjonqurbonov0514-lgtm.github.io/umt-miniapp/"
CHANNEL_URL = "https://t.me/Umt0514"

dp = Dispatcher()


def start_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🚀 UMT Rush’ni ochish",
                    web_app=WebAppInfo(url=MINI_APP_URL),
                )
            ],
            [
                InlineKeyboardButton(
                    text="📢 Rasmiy kanal (@Umt0514)",
                    url=CHANNEL_URL,
                )
            ],
            [
                InlineKeyboardButton(
                    text="💎 UMT token va qoidalar",
                    callback_data="umt_info",
                )
            ],
        ]
    )


@dp.message(CommandStart())
async def handle_start(message: Message) -> None:
    ism = message.from_user.first_name if message.from_user else "do‘st"
    matn = (
        f"Assalomu alaykum, {ism}! 👋\n\n"
        "<b>UMT Rush</b> botiga xush kelibsiz!\n"
        "• O‘yinda tanga yig‘ing va vazifalarni bajaring\n"
        "• Ayirboshlash kursi: <b>10 tanga = 1 UMT</b>\n"
        "• Rasmiy kanal: @Umt0514\n\n"
        "O‘yinni boshlash uchun pastdagi tugmani bosing:"
    )
    await message.answer(matn, reply_markup=start_keyboard(), parse_mode="HTML")


@dp.callback_query(F.data == "umt_info")
async def handle_info(callback: CallbackQuery) -> None:
    matn = (
        "📌 <b>UMT Rush qoidalari:</b>\n"
        "1. Raund davomida tangalarni bosing, bombalardan ehtiyot bo‘ling.\n"
        "2. Vazifalarni bajarib, qo‘shimcha tanga to‘plang.\n"
        "3. Har <b>10 tanga = 1 UMT</b> token hisoblanadi."
    )
    await callback.message.answer(matn, parse_mode="HTML")
    await callback.answer()


async def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN muhit o‘zgaruvchisi kiritilmagan")
    bot = Bot(token=BOT_TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
