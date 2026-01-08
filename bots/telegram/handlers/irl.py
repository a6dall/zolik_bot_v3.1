import logging
from aiogram import Router, F
from aiogram.filters import Command, or_f
from aiogram.types import Message

from bots.telegram.misc.handlers import process_checkin
from common.state import STATE_IRL

log = logging.getLogger(__name__)

router = Router()


@router.message(or_f(
    Command("irl"),
    Command("ирл"),
    F.text.lower() == "irl",
    F.text.lower() == "ирл"
))
async def irl_handler(msg: Message):
    await process_checkin(msg, STATE_IRL, "irl")
