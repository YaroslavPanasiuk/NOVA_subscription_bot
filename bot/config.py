import os
from dotenv import load_dotenv

load_dotenv()


class Config:

    BOT_TOKEN = os.getenv("TELEGRAM_TOKEN")
    ADMINS = [int(id) for id in os.getenv("ADMINS", "").split(",")]
    GOOGLE_SERVICE_ACCOUNT_JSON = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON")
    SHEET_KEY = os.getenv("SHEET_KEY")
    SHEET_NAME = os.getenv("SHEET_NAME")
    
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN not found in .env file")

config = Config()