# handlers/admin.py
import asyncio
from aiogram import Bot, Router, types, F
from bot.utils.filters import IsAdmin
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from aiogram.filters import Command, CommandObject
from bot.dialogue_lines import Lexicon
from bot.db import database
from bot.keyboards import *
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

router = Router()
router.message.filter(IsAdmin())

class AdminStates(StatesGroup):
    waiting_for_response = State()

@router.callback_query(F.data.startswith("reply"))
async def send_answer(callback: types.CallbackQuery, state: FSMContext):
    msg_id = int(callback.data.split(":")[1])
    usr_id = int(callback.data.split(":")[2])
    await state.update_data(msg_id=msg_id)
    await state.update_data(usr_id=usr_id)
    await callback.bot.send_message(chat_id=callback.from_user.id, text=Lexicon.REPLY_AWAITING)
    await callback.answer()
    await state.set_state(AdminStates.waiting_for_response)
    
@router.message(AdminStates.waiting_for_response)
async def awaiting_answer(message: types.Message, state: FSMContext):
    message_data = await state.get_data()
    try:
        await message.bot.send_message(chat_id=message_data.get("usr_id"),text=Lexicon.ANSWER_RECEIVEED)
        await message.copy_to(chat_id=message_data.get("usr_id"), reply_parameters=types.ReplyParameters(message_id=message_data.get("msg_id")))
        await message.reply(Lexicon.ANSWER_FORWARDED)
    except Exception as e:
        print(f"Failed to send to {id}: {e}")
    await state.clear()