import aiogram
import requests
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message

API_URL = "http://127.0.0.1:8000"

BOT_TOKEN = "8785373100:AAGEbRimKj0hLBJG3MgIrRY6tkI9V2h3TLM"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)


@dp.message_handler(commands=["start"])
async def start(message: Message):
    await message.answer("Привет! Напиши заметку, и я её сохраню.")


@dp.message_handler(commands=["notes"])
async def get_notes(message: Message):
    response = requests.get(f"{API_URL}/notes")
    data = response.json()

    if not data["notes"]:
        await message.answer("Заметок нет.")
        return

    text = "\n".join([f"{n[0]}. {n[1]}" for n in data["notes"]])
    await message.answer(text)


@dp.message_handler()
async def add_note(message: Message):
    requests.post(f"{API_URL}/notes", json={"text": message.text})
    await message.answer("Заметка сохранена!")


if __name__ == "__main__":
    aiogram.utils.executor.start_polling(dp)
