# Social Media Bot
# 12/16/2026
# bluesky.py

import requests
from datetime import datetime, timezone
import config

def post_to_bluesky(title: str, video_url: str):
    session_resp = requests.post(
        "https://bsky.social/xrpc/com.atproto.server.createSession",
        json={
            "identifier": config.BLUESKY_HANDLE,
            "password": config.BLUESKY_APP_PASSWORD,
        },
        timeout=15,
    )
    session_resp.raise_for_status()
    session = session_resp.json()

    record = {
        "text": f"New video: {title}\n{video_url}",
        "createdAt": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
    }
    post_resp = requests.post(
        "https://bsky.social/xrpc/com.atproto.repo.createRecord",
        headers={"Authorization": f"Bearer {session['accessJwt']}"},
        json={
            "repo": session["did"],
            "collection": "app.bsky.feed.post",
            "record": record,
        },
        timeout=15,
    )
    post_resp.raise_for_status()
    return post_resp.json()