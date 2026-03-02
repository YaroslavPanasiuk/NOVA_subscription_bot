from aiogram import Dispatcher
from . import start, admin

def register_handlers(dp: Dispatcher):
    dp.include_router(start.main_router)
    dp.include_router(admin.router)
    dp.include_router(start.default_router)
