import asyncio
import logging
from pathlib import Path
from aiogram import Bot, Dispatcher
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web
from aiogram.client.default import DefaultBotProperties
from aiogram.storage.redis import RedisStorage
from config import BOT_TOKEN, WEBHOOK_URL, REDIS_URL
from loader import load_routers_from_dir
WEBHOOK_PATH = "/webhook"

# Configure logging
logging.basicConfig(level=logging.INFO)

async def on_startup(bot: Bot) -> None:
    await bot.set_webhook(WEBHOOK_URL)

async def on_shutdown(bot: Bot) -> None:
    await bot.delete_webhook()

async def main() -> None:
    storage = RedisStorage.from_url(REDIS_URL)
    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    dp = Dispatcher(storage=storage)

    # Auto-load routers from handler directories
    handlers_dir = Path("handlers")
    
    for router in load_routers_from_dir(handlers_dir / "commands"):
        dp.include_router(router)
    
    for router in load_routers_from_dir(handlers_dir / "messages"):
        dp.include_router(router)
    
    for router in load_routers_from_dir(handlers_dir / "callbacks"):
        dp.include_router(router)
    
    # Setup webhook
    webhook_requests_handler = SimpleRequestHandler(
        dispatcher=dp, bot=bot, endpoint=WEBHOOK_PATH
    )
    app = web.Application()
    webhook_requests_handler.register(app, path=WEBHOOK_PATH)
    setup_application(app, dp, bot=bot)

    await on_startup(bot)
    try:
        await web.run_app(app, host="0.0.0.0", port=8080)
    finally:
        await on_shutdown(bot)

if __name__ == "__main__":
    asyncio.run(main())
