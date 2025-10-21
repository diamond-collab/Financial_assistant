# Импорты встроенных библиотек

# Импорты внешних библиотек
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.bot import DefaultBotProperties

# Импорты внешних модулей
from app.core.config import TOKEN
from app.core.logger import get_logger
from app.bot.handlers import routers

logger = get_logger(__name__)

bot = Bot(TOKEN, default=DefaultBotProperties(parse_mode='HTML'))
dp = Dispatcher()

async def start_bot():
    await bot.delete_webhook(drop_pending_updates=True)

    # Регистрируем роутеры
    for router in routers:
        dp.include_router(router)

    try:
        logger.info('Starting bot...')
        await dp.start_polling(bot)
    finally:
        logger.info('Stopping bot...')

if __name__ == '__main__':
    asyncio.run(start_bot())