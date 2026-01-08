import re
from aiogram import Router, F
from aiogram.filters import or_f, Command
from aiogram.types import Message
from common.state import STATE_DS
from bots.discord.bot import get_discord_bot
from bots.telegram.misc.handlers import process_checkin

router = Router()

# Принимаем HH, HH:MM, HH.MM
TIME_PATTERN = re.compile(r"^(?:[01]?\d|2[0-3])(?::[0-5]\d|(?:\.[0-5]\d)?)?$")

def normalize_time(raw: str) -> str:
    """Приводит время к формату HH:MM"""
    raw = raw.replace(".", ":")  # заменяем точку на двоеточие
    if ":" not in raw:
        raw = f"{raw}:00"
    h, m = raw.split(":")
    return f"{int(h):02d}:{int(m):02d}"


@router.message(
    or_f(
        Command("ds"),
        Command("дс"),
        F.text.lower().regexp(r"^ds(\s|$)"),
        F.text.lower().regexp(r"^дс(\s|$)")
    )
)
async def ds_handler(msg: Message):
    parts = msg.text.strip().split(maxsplit=1)
    time_arg = None

    if len(parts) > 1:
        time_candidate = parts[1].strip()
        if TIME_PATTERN.match(time_candidate):
            time_arg = normalize_time(time_candidate)
        else:
            await msg.reply(
                "❌ Неверный формат времени. Используй `HH`, `HH:MM` или `HH.MM`",
                parse_mode="Markdown"
            )
            return

    await get_discord_bot().wait_until_ready()
    await process_checkin(msg, STATE_DS, "ds", time_arg=time_arg)
