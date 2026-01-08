from aiogram import Router, F
from aiogram.filters import Command, or_f
from aiogram.types import Message

from bots.telegram.core import tg_bot
from bots.telegram.misc.escape_md import escape_md

router = Router()


@router.message(or_f(
    Command("all"),
    Command("все"),
    F.text.lower() == "all",
    F.text.lower() == "все"
))
async def all_handler(message: Message):
    admins = await tg_bot.get_chat_administrators(message.chat.id)
    admins_md = " ".join(
        f"[{a.user.full_name}](tg://user?id={a.user.id})"
        for a in admins
    ) or escape_md("никого")

    await message.answer(f"**{message.from_user.username}** че-то хочет от вас 😴\n\n"
                         f"{admins_md}", parse_mode="Markdown")
