# Импорты встроенных библиотек
from datetime import datetime, timezone

# Импорт внешних библиотек
from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command

# Импорты внешних модулей
from app.db.session import AsyncSessionLocal
from app.services.user_service import get_user_by_telegram_id
from app.core.logger import get_logger
from app.bot.all_state.state import RegisterUser

logger = get_logger(__name__)

router = Router()

@router.message(Command('start'))
async def start(message: Message, state: FSMContext) -> None:
    welcome_message = ("<b>Привет!👋 Я твой финансовый помощник🤖</b>\n\n"
                       "<b><i>Вот что я умею 🤳</i></b>\n"
                       "<i>- Записать расходы 📝</i>\n"
                       "<i>- Показать расходы за определенный период 📅</i>\n"
                       "<i>- Скачать файл со всеми расходами 📂</i>\n")

    # Получаем telegram_id пользователя
    telegram_id = message.from_user.id
    logger.info(f'✅Получен {telegram_id}')
    # Записываем telegram_id во временное хранилище
    await state.update_data(telegram_id=telegram_id)

    # Получаем сессию
    async with AsyncSessionLocal() as session:
        logger.info(f'Подключение к БД для пользователя {telegram_id}')

        user = await get_user_by_telegram_id(session, str(telegram_id))
        if user: # Если пользователь есть
            logger.info(f'Пользователь {telegram_id} найден {user.username}')
            await message.answer(welcome_message)
        else: # Если нет - создаем нового
            logger.info(f'Пользователь {telegram_id} не найден, начинаем регистрацию')
            await message.answer(
                '<b>Вижу что ты тут впервые. 🙈 Пожалуйста пройди короткую регистрацию</b>\n\n'
                '<i>Введи свое имя</i>')
            # Переключаем состояние на ввод имени
            await state.set_state(RegisterUser.input_name)


