from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton


# ichki knopka -> Inline Keyboard
til_tanlash_keybaord = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="O'zbekcha", callback_data='uz'),
        InlineKeyboardButton(text="Русский", callback_data='ru'),
        InlineKeyboardButton(text="English", callback_data='en'),
    ]
])
