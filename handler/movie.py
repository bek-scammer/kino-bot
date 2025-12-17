from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from config import admin
from button import subscribe_keyboard
from utils import check_subscription


router = Router()

MOVIES = {
    "101": "BAACAgIAAxkBAAM7aUNGZwEsBG4IWtRpNbGo-BcxwSUAAomJAAKvqxlKIfzjvT7dyT82BA",
    "102": "BAACAgIAAxkBAAM7aUNGZwEsBG4IWtRpNbGo-BcxwSUAAomJAAKvqxlKIfzjvT7dyT82BA",
    "103": "BAACAgIAAxkBAAM7aUNGZwEsBG4IWtRpNbGo-BcxwSUAAomJAAKvqxlKIfzjvT7dyT82BA",
}

@router.callback_query(F.data == "check_sub")
async def check_sub_callback(callback: CallbackQuery):
    if await check_subscription(callback.bot, callback.from_user.id):
        await callback.message.edit_text(
            "✅ Obuna tasdiqlandi!\n\n🎬 Kino kodini yuboring:"
        )
    else:
        await callback.answer(
            "❌ Siz hali obuna bo‘lmagansiz!",
            show_alert=True
        )
@router.message(F.video)
async def get_video_file_id(message: Message):
    
    if message.from_user.id not in admin:
        return

    await message.answer(
        f"🎥 VIDEO FILE_ID:\n\n{message.video.file_id}"
    )


@router.message()
async def movie_handler(message: Message):
    if not await check_subscription(message.bot, message.from_user.id):
        await message.answer(
            "❗ Avval kanalga obuna bo‘ling:",
            reply_markup=subscribe_keyboard()
        )
        return

    code = message.text.strip()

    if code in MOVIES:
        await message.answer_video(MOVIES[code])
    else:
        await message.answer("❌ Bunday kino mavjud emas")
        
