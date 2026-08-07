import os

from dotenv import load_dotenv

load_dotenv()

YAHOO_CLIENT_ID = os.environ.get("YAHOO_CLIENT_ID", "")
YAHOO_CLIENT_SECRET = os.environ.get("YAHOO_CLIENT_SECRET", "")
YAHOO_REDIRECT_URI = os.environ.get("YAHOO_REDIRECT_URI", "https://localhost:3007")
DISCORD_WEBHOOK_URL = os.environ.get("DISCORD_WEBHOOK_URL", "")
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///./data/fantasy_analyzer.db")
