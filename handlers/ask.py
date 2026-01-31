from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from llm_client import LLMClient


router = Router()
llm_client = LLMClient()


@router.message(Command("ask"))
async def ask_handler(message: Message) -> None:
    text = message.text.replace("/ask", "").strip()

    if not text:
        await message.answer("Задайте вопрос после команды /ask")
        return

    await message.answer("Думаю...")

    answer = await llm_client.ask(text)
    await message.answer(answer)
