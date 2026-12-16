# Social Media Bot
# 12/16/2026
# youtube_pubsub.py

import feedparser
import requests
import config

def subscribe(mode: str = "subscribe"):
    data = {
        "hub.callback": config.CALLBACK_URL,
        "hub.topic": config.TOPIC_URL,
        "hub.verify": "async",
        "hub.mode": mode,
        "hub.secret": config.HUB_SECRET,
        "hub.lease_seconds": str(8 * 24 * 60 * 60),
    }
    resp = requests.post(config.HUB_URL, data=data, timeout=15)
    resp.raise_for_status()
    print(f"[pubsub] {mode} request sent, status={resp.status_code}")

def parse_notification(body: bytes):
    feed = feedparser.parse(body)
    videos = []
    for entry in feed.entries:
        vid = entry.get("yt_videoid")
        title = entry.get("title", "Untitled")
        if vid:
            videos.append((vid, title, f"https://youtu.be/{vid}"))
    return videos