import os, asyncio, logging
import dotenv
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command


logging.basicConfig(level=logging.INFO)

load_dotenv(".env")
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("BOT_TOKEN не найден. Заполни .env и сохрани файл.")

bot = Bot(token=TOKEN)
dp = Dispatcher()
v
# --- Клавиатура ---
main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Начать тест")],
        [KeyboardButton(text="О боте")]
    ],
    resize_keyboard=True
)

# --- Команда /start ---
@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Привет! Я AcadisAI. Помогу выбрать профессию и университет!\nВыбери опцию ниже:",
        reply_markup=main_kb
    )

# --- Обработка кнопки «Начать тест» ---
@dp.message(lambda m: m.text == "Начать тест")
async def start_test(message: Message):
    await message.answer("🚀 Отлично! Давай начнём тест. (позже добавим вопросы)")

# --- Обработка кнопки «О боте» ---
@dp.message(lambda m: m.text == "О боте")
async def about_bot(message: Message):
    await message.answer("ℹ️ Я бот AcadisAI. Помогаю школьникам и студентам выбрать профессию и университет.")

async def main():
    logging.info("Бот запускается…")
    await dp.start_polling(bot, skip_updates=True)

if __name__ == "__main__":
    asyncio.run(main())
