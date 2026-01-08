import logging
from aiogram import Dispatcher, Router
from .core import tg_bot
from .handlers import call_router, ds_router, irl_router, all_router, help_router, muster_router
from common.logging import setup as setup_logging

log = logging.getLogger(__name__)

dp = Dispatcher()
router = Router()

dp.include_routers(
    call_router,
    ds_router,
    irl_router,
    all_router,
    help_router,
    muster_router
)


async def start_telegram_bot():
    setup_logging()
    log.info("Starting Telegram polling")
    await dp.start_polling(tg_bot)
