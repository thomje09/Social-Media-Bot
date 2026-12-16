# Social Media Bot
# 12/16/2026
# state.py

import json, os

STATE_FILE = "state.json"

def load_state():
    if(not os.path.exists(STATE_FILE)):
        return {"last_video_id": None}
    with open(STATE_FILE) as f:
        return json.load(f)

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)

def is_new(video_id):
    return load_state().get("last_video_id") != video_id

def mark_posted(video_id):
    save_state({"last_video_id": video_id})