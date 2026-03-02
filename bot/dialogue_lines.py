import gspread
import random
import re
from bot.config import config
from aiogram.filters import Filter
from aiogram.types import Message


class Lexicon:
    REPORTS_BUTTON = "📊 Звіти"
    PROFILE_BUTTON = "💰 Мій профіль"
    REFERAL_BUTTON = "🔗 Реферальна програма"
    MERCH_BUTTON = "🛍️ Мерч"
    SPECIAL_CONTENT_BUTTON = "🔒 Особливий контент"
    QUESTIONS_BUTTON = "❓ Запитання / Зворотній зв'язок"
    QUESTION_AWAITING = "Напиши мені своє запитання, і я передам його в тех підтримку"
    QUESTION_FORWARDED = "Передав твоє повідомлення. Надішлю відповідь сьогодні-завтра"
    REPLY_BUTTON = "Відповісти"
    ANSWER_RECEIVEED = "Ось відповідь на твоє питання:"
    ANSWER_FORWARDED = "Відповідь надіслана"
    REPLY_AWAITING = "Напиши відповідь на запитання і я передам її користувачу"




    START_WELCOME = "Welcome!"
    ASK_FULLNAME = "Enter your name:"
    SUCCESS_ACTION = "Done!"
    START_MSG="""hello"""


def select_random_line(key):
    value = getattr(Lexicon, key)
    return random.choice(value.split(';;'))
