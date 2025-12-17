from aiogram import Router, types
from aiogram.filters import CommandStart
from button import subscribe_keyboard
from config import kanal_id
from utils import check_subscription   

router = Router()

@router.message(CommandStart())
async def start_handler(message: types.Message):
    if not await check_subscription(message.bot, message.from_user.id):
        await message.answer(
            "❗ Botdan foydalanish uchun avval kanalimizga obuna bo‘ling:",
            reply_markup=subscribe_keyboard()
        )
    else:
        await message.answer("🎬 Kino kodini yuboring:")
