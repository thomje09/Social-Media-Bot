# Social Media Bot
# 12/16/2026
# config.py

import os
from dotenv import load_dotenv

load_dotenv()

YOUTUBE_CHANNEL_ID = os.environ["YOUTUBE_CHANNEL_ID"]
BLUESKY_HANDLE = os.environ["BLUESKY_HANDLE"]
BLUESKY_APP_PASSWORD = os.environ["BLUESKY_APP_PASSWORD"]
CALLBACK_URL = os.environ["CALLBACK_URL"]
HUB_SECRET = os.environ["HUB_SECRET"]
PORT = int(os.getenv("PORT", "5000"))

TOPIC_URL = f"https://www.youtube.com/feeds/videos.xml?channel_id={YOUTUBE_CHANNEL_ID}"
HUB_URL = "https://pubsubhubbub.appspot.com/subscribe"