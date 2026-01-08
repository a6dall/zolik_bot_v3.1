import logging
from aiogram import types, Router
from aiogram.enums import ParseMode
from aiogram.exceptions import TelegramBadRequest

from bots.telegram.keyboards.inline import main_keyboard
from bots.telegram.misc.text_builder_ds import build_text as build_text_ds
from bots.telegram.misc.text_builder_irl import build_text as build_text_irl
from bots.telegram.misc.escape_md import escape_md
from common.state import STATE_DS, STATE_IRL

log = logging.getLogger(__name__)
router = Router()


# === Discord-событие ===
@router.callback_query(lambda c: c.data in ("ds:coming", "ds:busy"))
async def cb_ds_handler(query: types.CallbackQuery):
    who_name = escape_md(query.from_user.full_name)
    who_md = f"[{who_name}](tg://user?id={query.from_user.id})"

    if query.data == "ds:coming":
        STATE_DS.coming.add(who_md)
        STATE_DS.busy.discard(who_md)
    else:
        STATE_DS.busy.add(who_md)
        STATE_DS.coming.discard(who_md)

    text = await build_text_ds(query.bot)
    try:
        await query.bot.edit_message_text(
            text,
            chat_id=STATE_DS.chat_id,
            message_id=STATE_DS.message_id,
            reply_markup=main_keyboard("ds"),
            parse_mode=ParseMode.MARKDOWN_V2,
            disable_web_page_preview=True,
        )
    except TelegramBadRequest:
        pass

    await query.answer()
    log.info("Updated DS list after %s", query.data)


# === IRL-событие ===
@router.callback_query(lambda c: c.data in ("irl:coming", "irl:busy"))
async def cb_irl_handler(query: types.CallbackQuery):
    who_name = escape_md(query.from_user.full_name)
    who_md = f"[{who_name}](tg://user?id={query.from_user.id})"

    if query.data == "irl:coming":
        STATE_IRL.coming.add(who_md)
        STATE_IRL.busy.discard(who_md)
    else:
        STATE_IRL.busy.add(who_md)
        STATE_IRL.coming.discard(who_md)

    text = await build_text_irl(query.bot)
    try:
        await query.bot.edit_message_text(
            text,
            chat_id=STATE_IRL.chat_id,
            message_id=STATE_IRL.message_id,
            reply_markup=main_keyboard("irl"),
            parse_mode=ParseMode.MARKDOWN_V2,
            disable_web_page_preview=True,
        )
    except TelegramBadRequest:
        pass

    await query.answer()
    log.info("Updated IRL list after %s", query.data)
