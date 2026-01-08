"""Чтение настроек из .env.example (python-dotenv)."""
import os
from aiohttp import BasicAuth
from dotenv import load_dotenv

load_dotenv()

TG_TOKEN       = os.getenv("TG_TOKEN")
DISCORD_TOKEN  = os.getenv("DISCORD_TOKEN")

VC_ID          = int(os.getenv("VC_ID", 0))