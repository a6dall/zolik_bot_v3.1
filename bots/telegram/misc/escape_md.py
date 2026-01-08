import re

_MD_V2_SPECIALS = r"_*[\]()~`>#+-=|{}.!"

def escape_md(text: str) -> str:
    """
    Экранирует все спец-символы MarkdownV2.
    Используйте вместо устаревшего aiogram.utils.markdown.escape_md.
    """
    return re.sub(f"([{re.escape(_MD_V2_SPECIALS)}])", r"\\\1", text)