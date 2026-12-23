import asyncio
import os
import requests
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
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
FIREBASE_DB_URL = "https://umt-rush-default-rtdb.firebaseio.com"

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


@dp.message(Command("stat"))
async def handle_stat(message: Message) -> None:
    try:
        resp = requests.get(f"{FIREBASE_DB_URL}/users.json", timeout=10)
        data = resp.json()
    except Exception as e:
        await message.answer(f"Xatolik: bazaga ulanib bo‘lmadi.\n{e}")
        return

    if not data or not isinstance(data, dict):
        await message.answer("Hozircha bazada hech qanday o‘yinchi yo‘q.")
        return

    total_users = len(data)
    total_coins = 0
    players = []

    for uid, info in data.items():
        if isinstance(info, dict):
            coins = int(info.get("coins", 0))
            name = info.get("name", "O‘yinchi")
            total_coins += coins
            players.append((coins, name))

    players.sort(reverse=True, key=lambda x: x[0])
    top_text = "\n".join(
        [f"{i+1}. {name} — {coins:,} tanga" for i, (coins, name) in enumerate(players[:10])]
    )

    matn = (
        "📊 <b>UMT RUSH Statistika</b>\n\n"
        f"👥 Jami o‘yinchilar: <b>{total_users}</b>\n"
        f"🪙 Jami yig‘ilgan tangalar: <b>{total_coins:,}</b>\n\n"
        f"🏆 <b>Top 10 o‘yinchilar:</b>\n{top_text}"
    )
    await message.answer(matn, parse_mode="HTML")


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
