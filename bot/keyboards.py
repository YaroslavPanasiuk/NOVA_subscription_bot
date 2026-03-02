from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from datetime import datetime, timedelta
from aiogram.filters.callback_data import CallbackData
from aiogram.types import ReplyKeyboardMarkup
from bot.db import database
from bot.dialogue_lines import select_random_line, Lexicon

def get_main_menu_keyboard() -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    builder.button(text=Lexicon.REPORTS_BUTTON)
    builder.button(text=Lexicon.PROFILE_BUTTON)
    builder.button(text=Lexicon.REFERAL_BUTTON)
    builder.button(text=Lexicon.MERCH_BUTTON)
    builder.button(text=Lexicon.SPECIAL_CONTENT_BUTTON)
    builder.button(text=Lexicon.QUESTIONS_BUTTON)
    
    builder.adjust(2)
    
    return builder.as_markup(
        resize_keyboard=True,
        is_persistent=True,
        input_field_placeholder="Select an action..."
    )

def get_question_reply_kb(message):
    builder = InlineKeyboardBuilder()
    builder.button(text=Lexicon.REPLY_BUTTON, callback_data=f"reply:{message.message_id}:{message.from_user.id}")
    return builder.as_markup()