from aiogram.types import Message
from aiogram import Router, F
from aiogram.filters import Command, or_f

router = Router()


@router.message(or_f(
    Command("help"),
    Command("хелп"),
    F.text.lower() == "help",
    F.text.lower() == "хелп"
))
async def help_handler(message: Message):
    text = (
        "👊🏾 <b>Сап, хоуми</b>\n"
        "Я — <b>Кизяка</b>, твой движ-контролёр. Вот что я умею:\n\n"
        "🔊 <b>/all</b> — позвать всех в голос (все, all)\n"
        "🎧 <b>/ds</b> — сбор в Discord (дс, ds)\n"
        "🌍 <b>/irl</b> — движ в реальной жизни (ирл, irl)\n"
        "🎥 <b>/muster</b> — перекличка кружками (muster, перекличка)\n\n"
        "💡 Команды работают <u>и без слэша</u>: просто <code>дс</code>, <code>irl</code>, <code>перекличка</code> и т.п."
    )
    await message.answer(text, parse_mode="HTML")


