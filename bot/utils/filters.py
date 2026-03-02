from aiogram.filters import BaseFilter, Filter
from aiogram.types import Message
from bot.config import config
from bot.dialogue_lines import Lexicon

class IsAdmin(BaseFilter):
    async def __call__(self, message: Message) -> bool:
        admin_ids = config.ADMINS
        for id in admin_ids:
            if message.from_user.id == id:
                return True
        return False
    
class IsNotRegistered(BaseFilter):
    async def __call__(self, message: Message) -> bool:
        return False

class LexiconFilter(Filter):
    def __init__(self, key: str):
        self.key = key

    async def __call__(self, message: Message) -> bool:
        expected_text = getattr(Lexicon, self.key, None)
        return message.text == expected_text