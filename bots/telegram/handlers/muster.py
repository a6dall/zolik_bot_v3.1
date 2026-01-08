from aiogram import Router, F
from aiogram.filters import or_f, Command
from aiogram.types import Message
from bots.telegram.core import tg_bot
from bots.telegram.misc.escape_md import escape_md

router = Router()


@router.message(or_f(
    Command("muster"),
    Command("перекличка"),
    F.text.lower() == "muster",
    F.text.lower() == "перекличка"
))
async def muster_handler(message: Message):
    admins = await tg_bot.get_chat_administrators(message.chat.id)
    admins_md = " ".join(
        f"[{a.user.full_name}](tg://user?id={a.user.id})"
        for a in admins
    ) or escape_md("никого")

    text = (f"**❗️ПЕРЕКЛИЧКА❗️**\n"
            f"{message.from_user.username} хочет увидеть ваши рожи 👅\n\n"
            f"{admins_md}")
    await message.answer(text=text,
                         parse_mode="Markdown")
