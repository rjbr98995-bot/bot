import json

def load():
    try:
        return json.load(open("data.json", encoding="utf-8"))
    except:
        return {}

def save(d):
    json.dump(d, open("data.json", "w", encoding="utf-8"), ensure_ascii=False)

def load_l():
    try:
        return json.load(open("lang.json", encoding="utf-8"))
    except:
        return {}

def save_l(d):
    json.dump(d, open("lang.json", "w", encoding="utf-8"), ensure_ascii=False)

def load_a():
    try:
        return json.load(open("alerts.json", encoding="utf-8"))
    except:
        return {}

def save_a(d):
    json.dump(d, open("alerts.json", "w", encoding="utf-8"), ensure_ascii=False)

def L(uid):
    return load_l().get(str(uid), "ar")

def T(uid, ar, en):
    return ar if L(uid) == "ar" else en

def B(t):
    return f"<b>{t}</b>"
