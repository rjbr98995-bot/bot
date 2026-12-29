import os
import requests
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from utils import L, T, B

TMDB_KEY = os.getenv("TMDB_KEY")
TMDB = "https://api.themoviedb.org/3"

def lang_kb():
    return InlineKeyboardMarkup([[InlineKeyboardButton("Arabic | English", callback_data="lang")]])

async def search(u, c):
    uid = str(u.effective_user.id)
    q = u.message.text
    lang = "ar" if L(uid) == "ar" else "en"
    r = requests.get(f"{TMDB}/search/tv", params={"api_key": TMDB_KEY, "language": lang, "query": q}).json().get("results", [])
    if not r:
        await u.message.reply_text(B(T(uid, "ملقيتش حاجة بالاسم ده", "Nothing found")), parse_mode="HTML")
        return
    s = r[0]
    sid = str(s["id"])
    title = s.get("name")
    d = requests.get(f"{TMDB}/tv/{sid}", params={"api_key": TMDB_KEY, "language": lang}).json()
    total = d.get("number_of_episodes", 0)
    seasons = d.get("number_of_seasons", 0)
    ov = s.get("overview", "")[:250]
    add = T(uid, "اضف لقايمتي", "Add to my list")
    seas_t = T(uid, "موسم", "Seasons")
    ep_t = T(uid, "حلقة", "Episodes")
    cap = B(f"{title}\n\nRating: {s.get('vote_average')} | {seasons} {seas_t} | {total} {ep_t}\n\n{ov}")
    kb = [[InlineKeyboardButton(add, callback_data=f"add|{sid}|{title}|{total}")], [InlineKeyboardButton("Arabic | English", callback_data="lang")]]
    photo = s.get("poster_path")
    if photo:
        await u.message.reply_photo(f"https://image.tmdb.org/t/p/w500{photo}", caption=cap, parse_mode="HTML", reply_markup=InlineKeyboardMarkup(kb))
    else:
        await u.message.reply_text(cap, parse_mode="HTML", reply_markup=InlineKeyboardMarkup(kb))
