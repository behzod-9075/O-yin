
import asyncio
import os
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN sozlanmagan!")

bot = Bot(token=TOKEN)
dp = Dispatcher()

CARS = [
    "Cobalt", "Gentra", "Nexia 1", "Nexia 2",
    "Nexia 3", "Lacetti", "Damas", "Spark",
    "Matiz", "Malibu", "Onix", "Tracker",
    "Captiva", "BYD"
]

OPTIONS = {
    "rang": ["Oq", "Qora", "Qizil", "Ko'k", "Kulrang"],
    "disk": ["Sport", "Klassik", "Qora disk"],
    "fara": ["LED", "Linza", "Klassik"],
    "uslub": ["Sport", "Street", "Elegant"]
}

def main_menu():
    kb = InlineKeyboardBuilder()
    kb.button(text="🚘 Mashina tanlash", callback_data="cars")
    kb.button(text="ℹ️ Bot haqida", callback_data="about")
    kb.adjust(1)
    return kb.as_markup()

def car_menu():
    kb = InlineKeyboardBuilder()
    for i, car in enumerate(CARS):
        kb.button(text="🚗 " + car, callback_data=f"car:{i}")
    kb.adjust(2)
    return kb.as_markup()

def tuning_menu(car_id):
    kb = InlineKeyboardBuilder()
    for key, title in [
        ("rang", "🎨 Rang"),
        ("disk", "🛞 Disk"),
        ("fara", "💡 Fara"),
        ("uslub", "🏎️ Uslub")
    ]:
        kb.button(text=title, callback_data=f"part:{key}:{car_id}")
    kb.button(text="⬅️ Bosh menyu", callback_data="home")
    kb.adjust(2)
    return kb.as_markup()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "🇺🇿 UZ TUNING BOT\n\n"
        "O'zbekistondagi mashinalar uchun tuning tanlang!",
        reply_markup=main_menu()
    )

@dp.callback_query(F.data == "home")
async def home(call: CallbackQuery):
    await call.message.edit_text(
        "🇺🇿 UZ TUNING\nBosh menyu:",
        reply_markup=main_menu()
    )
    await call.answer()

@dp.callback_query(F.data == "cars")
async def cars(call: CallbackQuery):
    await call.message.edit_text(
        "🚘 Mashinangizni tanlang:",
        reply_markup=car_menu()
    )
    await call.answer()

@dp.callback_query(F.data.startswith("car:"))
async def choose_car(call: CallbackQuery):
    car_id = int(call.data.split(":")[1])
    car = CARS[car_id]
    await call.message.edit_text(
        f"🚗 Tanlangan mashina: {car}\n\n"
        "Qaysi tuning kerak?",
        reply_markup=tuning_menu(car_id)
    )
    await call.answer()

@dp.callback_query(F.data.startswith("part:"))
async def choose_part(call: CallbackQuery):
    _, part, car_id = call.data.split(":")
    kb = InlineKeyboardBuilder()

    for i, option in enumerate(OPTIONS[part]):
        kb.button(
            text=option,
            callback_data=f"option:{part}:{car_id}:{i}"
        )

    kb.button(text="⬅️ Orqaga", callback_data=f"car:{car_id}")
    kb.adjust(2)

    await call.message.edit_text(
        f"Tanlang: {part.upper()}",
        reply_markup=kb.as_markup()
    )
    await call.answer()

@dp.callback_query(F.data.startswith("option:"))
async def choose_option(call: CallbackQuery):
    _, part, car_id, option_id = call.data.split(":")
    car = CARS[int(car_id)]
    option = OPTIONS[part][int(option_id)]

    await call.message.edit_text(
        f"✅ Tuning tanlandi!\n\n"
        f"🚗 Mashina: {car}\n"
        f"🔧 Qism: {part}\n"
        f"🎯 Tanlov: {option}\n\n"
        "Bu hozircha tanlov ro'yxati. "
        "Rasmda haqiqiy o'zgartirish keyingi bosqichda qo'shiladi.",
        reply_markup=tuning_menu(int(car_id))
    )
    await call.answer("Tanlov saqlandi!")

@dp.callback_query(F.data == "about")
async def about(call: CallbackQuery):
    await call.message.answer(
        "🇺🇿 UZ TUNING\n"
        "Mashina tuning tanlash uchun yaratilgan bot."
    )
    await call.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
    
