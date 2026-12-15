import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from app.config import config
from app.db import connect
from app.handlers import router

async def main():
    if not config.bot_token or "replace_me" in config.bot_token:
        raise RuntimeError("Укажите BOT_TOKEN в .env")
    logging.basicConfig(level=logging.INFO)
    bot = Bot(config.bot_token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    db = await connect()
    dp["db"] = db
    dp.include_router(router)
    try:
        await dp.start_polling(bot)
    finally:
        await db.close()
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
