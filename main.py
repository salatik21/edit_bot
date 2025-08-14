import os
import asyncio
from aiogram.fsm.storage.memory import MemoryStorage
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from keyboards import get_reply,get_inline_keyboard
import asyncio
from datetime import datetime
from aiogram.types import CallbackQuery



load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Выбирете кнопку", reply_markup=get_reply())

@dp.message(F.text == "Узнать время")
async def time_now(message: Message):
    time = datetime.now().strftime("%H:%M:%S")
    await message.answer(f"Сейчас {time}")

@dp.message(F.text == "Привет!")
async def reply_hello(message: Message):
    await message.answer("И тебе привет!")

@dp.message(Command("button"))
async def send_inline_button(message: Message):
    await message.answer("Вот твоя кнопка:", reply_markup=get_inline_keyboard())

@dp.callback_query(F.data == 'btn1')
async def button_pressed(callback: CallbackQuery):
    await callback.answer("пользователь энджини")
    await callback.message.answer("отличный выбор!")

@dp.callback_query(F.data == 'btn2')
async def button_pressed(callback: CallbackQuery):
    await callback.answer("пользователь май")
    await callback.message.answer("отличный выбор!")

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
