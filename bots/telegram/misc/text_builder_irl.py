from bots.telegram.misc.escape_md import escape_md
from common.state import STATE_IRL


# ─────────────────────────────────────────────────────────────────────────

async def build_text(tg_bot) -> str:
    """
    Собирает Markdown-текст.
    tg_bot — экземпляр Telegram-бота.
    d_bot  — (опц.) экземпляр Discord-клиента, если уже есть.
    """

    caller_md = (
        f"[{escape_md(STATE_IRL.caller_name)}](tg://user?id={STATE_IRL.caller_id})"
        if STATE_IRL.caller_id else escape_md("—")
    )

    coming = "\n".join(STATE_IRL.coming) or escape_md("никого")
    busy = "\n".join(STATE_IRL.busy) or escape_md("никого")

    admins = await tg_bot.get_chat_administrators(STATE_IRL.chat_id) if STATE_IRL.chat_id else []
    admins_md = " ".join(
        f"[{escape_md(a.user.full_name)}](tg://user?id={a.user.id})"
        for a in admins
    ) or escape_md("никого")

    return (
        f"{caller_md} предлагает оттянуться ИРЛ 🌴\\!\n\n"
        f"*✅ Придут* \\({len(STATE_IRL.coming)}\\)\\:\n{coming}\n\n"
        f"*❌ Заняты* \\({len(STATE_IRL.busy)}\\)\\:\n{busy}\n\n"
        f"{admins_md}"
    )
