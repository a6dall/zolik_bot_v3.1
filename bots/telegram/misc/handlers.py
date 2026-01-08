import logging
from aiogram.types import Message
from aiogram.enums import ParseMode

from bots.telegram.keyboards.inline import main_keyboard
from bots.telegram.misc import text_builder_ds, text_builder_irl

log = logging.getLogger(__name__)


async def process_checkin(msg: Message, state, cmd_name: str, time_arg=None):
    log.info("Received command from %s", msg.from_user.id)
    if time_arg:
        state.meeting_time = time_arg  # сохраняем время в STATE_DS
    # reset …
    state.chat_id = msg.chat.id
    state.message_id = None
    state.caller_id = msg.from_user.id
    state.caller_name = msg.from_user.full_name
    state.coming.clear()
    state.busy.clear()

    if cmd_name == "irl":
        text = await text_builder_irl.build_text(msg.bot)
        kb = main_keyboard("irl")
    else:
        text = await text_builder_ds.build_text(msg.bot)
        kb = main_keyboard("ds")

    sent = await msg.answer(
        text,
        reply_markup=kb,
        parse_mode=ParseMode.MARKDOWN_V2,
        disable_web_page_preview=True,
    )
    state.message_id = sent.message_id
    log.info("Sent message id=%s", sent.message_id)
