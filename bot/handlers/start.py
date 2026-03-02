import asyncio
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, FSInputFile, ReplyKeyboardRemove
from aiogram.filters import Command, or_f
from aiogram.fsm.state import State, StatesGroup
from bot.dialogue_lines import *
from bot.config import Config
from bot.dialogue_lines import Lexicon
from aiogram.fsm.context import FSMContext
from bot.keyboards import *
from bot.utils.filters import *

main_router = Router()
default_router = Router()

class GeneralStates(StatesGroup):
    waiting_for_response = State()

@main_router.message(Command("start"))
async def start_cmd(message: Message):
    await message.answer(Lexicon.START_MSG, reply_markup=get_main_menu_keyboard())

@main_router.message(or_f(Command("ask_question"),LexiconFilter("QUESTIONS_BUTTON")))
async def question_cmd(message: Message, state: FSMContext):
    await message.answer(Lexicon.QUESTION_AWAITING)
    await state.set_state(GeneralStates.waiting_for_response)
    
@main_router.message(GeneralStates.waiting_for_response)
async def send_help_message(message: Message, state: FSMContext):
    await state.clear()
    for id in Config.ADMINS:
        try:
            await message.bot.send_message(
                id, 
                text=f"{message.from_user.first_name} {message.from_user.last_name} (@{message.from_user.username}) Має питання:"
            )
            await message.forward(chat_id=id)
            await message.bot.send_message(id, text="☝️", reply_markup=get_question_reply_kb(message))
            await asyncio.sleep(0.05)
        except Exception as e:
            print(f"Failed to send to {id}: {e}")
    await message.reply(Lexicon.QUESTION_FORWARDED)

@default_router.message()
async def reply(message: Message):
    await message.answer(message.text)
