from aiogram import Bot
from config import kanal_id

async def check_subscription(bot: Bot, user_id: int) -> bool:
    try:
        member = await bot.get_chat_member(kanal_id, user_id)
        return member.status in ("member", "administrator", "creator")
    except:
        return False
