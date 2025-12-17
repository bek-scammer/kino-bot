from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def subscribe_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📢 Obuna bo‘lish",
                    url="https://t.me/loy_kino_kanali"
                )
            ],
            [
                InlineKeyboardButton(
                    text="✅ Tekshirish",
                    callback_data="check_sub"
                )
            ]
        ]
    )
