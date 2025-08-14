from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_reply():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='Узнать время')]
        ],
        resize_keyboard=True
    )
    return keyboard


def get_inline_keyboard():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
        InlineKeyboardButton(text='энхайпен', callback_data='btn1'),
        InlineKeyboardButton(text='эспа', callback_data='btn2')
        ]
    ])
    return keyboard

