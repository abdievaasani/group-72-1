import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from src.handlers import router
from db.database import init_db
from config import BOT_TOKEN





bot = Bot(token=BOT_TOKEN)  # это обьект или экземпляр класса 
dp = Dispatcher(storage=MemoryStorage() )           # обработчик входящих обновлений


async def main():
    init_db()
    dp.include_router(router)
    await dp.start_polling(bot)




if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
    