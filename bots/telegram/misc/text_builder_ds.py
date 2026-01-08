from typing import Optional

from bots.telegram.misc.escape_md import escape_md
from common.state import STATE_DS
from common.settings import VC_ID


# ─────────────────────────────────────────────────────────────────────────

async def build_text(tg_bot, d_bot: Optional["commands.Bot"] = None) -> str:
    if d_bot is None:
        from bots.discord.bot import get_discord_bot
        d_bot = get_discord_bot()

    caller_md = (
        f"[{escape_md(STATE_DS.caller_name)}](tg://user?id={STATE_DS.caller_id})"
        if STATE_DS.caller_id else escape_md("—")
    )

    vc = d_bot.get_channel(VC_ID) if d_bot else None
    chan_name = escape_md(vc.name) if vc else escape_md("—")
    voice_list = "\n".join(
        f"• {escape_md(m.display_name)}{' (AFK)' if m.id in STATE_DS.afk else ''}"
        for m in getattr(STATE_DS, "voice_members", [])
    ) or escape_md("никого")

    coming = "\n".join(STATE_DS.coming) or escape_md("никого")
    busy = "\n".join(STATE_DS.busy) or escape_md("никого")

    admins = await tg_bot.get_chat_administrators(STATE_DS.chat_id) if STATE_DS.chat_id else []
    admins_md = " ".join(
        f"[{escape_md(a.user.full_name)}](tg://user?id={a.user.id})"
        for a in admins
    ) or escape_md("никого")

    # Время сбора (если указано)
    meeting_time_line = (
        f"\n🕒 Время сбора: {escape_md(STATE_DS.meeting_time)}"
        if getattr(STATE_DS, "meeting_time", None) else ""
    )

    return (
        f"{caller_md} зовёт братков в дискорд\\!{meeting_time_line}\n\n"
        f"*Уже откисают 🍻:\\:*\n"
        f"```{chan_name}\n{voice_list}\n```\n"
        f"*✅ Придут* \\({len(STATE_DS.coming)}\\)\\:\n{coming}\n\n"
        f"*❌ Заняты* \\({len(STATE_DS.busy)}\\)\\:\n{busy}\n\n"
        f"{admins_md}"
    )
