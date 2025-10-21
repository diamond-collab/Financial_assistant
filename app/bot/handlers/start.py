# Импорт внешних библиотек
from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command


router = Router()

@router.message(Command('start'))
async def start(message: Message) -> None:
    welcome_message = ("<b>Привет!👋 Я твой финансовый помощник🤖</b>\n\n"
                       "<b><i>Вот что я умею🤳</i></b>\n"
                       "<i>- Записать расходы 📝</i>\n"
                       "<i>- Показать расходы за определенный период 📅</i>\n"
                       "<i>- Скачать файл со всеми расходами</i>\n")

    await message.answer(welcome_message)


