# Social Media Bot
# 12/16/2026
# app.py

import hashlib, hmac
from flask import Flask, request, abort
from apscheduler.schedulers.background import BackgroundScheduler

import config
from state import is_new, mark_posted
from posters.bluesky import post_to_bluesky
from youtube_pubsub import subscribe, parse_notification

app = Flask(__name__)

POSTERS = [post_to_bluesky]   # add post_to_reddit here later

def verify_signature(raw_body: bytes, header_sig: str) -> bool:
    if(not header_sig):
        return False
    expected = hmac.new(config.HUB_SECRET.encode(), raw_body, hashlib.sha1).hexdigest()
    return hmac.compare_digest(f"sha1={expected}", header_sig)


@app.route("/webhook/youtube", methods=["GET", "POST"])
def youtube_webhook():
    if(request.method == "GET"):
        return request.args.get("hub.challenge", ""), 200

    raw = request.get_data()
    sig = request.headers.get("X-Hub-Signature", "")
    if(not verify_signature(raw, sig)):
        abort(403)

    for vid, title, url in parse_notification(raw):
        if(is_new(vid)):
            print(f"[new video] {vid} — {title}")
            for poster in POSTERS:
                try:
                    poster(title, url)
                except Exception as e:
                    print(f"[poster failed] {poster.__name__}: {e}")
            mark_posted(vid)
    return "", 204


@app.route("/health")
def health():
    return {"status": "ok"}, 200


def start_scheduler():
    sched = BackgroundScheduler()
    sched.add_job(subscribe, "interval", days=4, args=["subscribe"])
    sched.start()
    subscribe("subscribe")


if(__name__ == "__main__"):
    start_scheduler()
    app.run(host="0.0.0.0", port=config.PORT)