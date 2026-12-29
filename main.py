import json, os, requests
from dotenv import load_dotenv
load_dotenv()
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
TOKEN = os.getenv("BOT_TOKEN")
TMDB_KEY = os.getenv("TMDB_KEY")
TMDB = "https://api.themoviedb.org/3"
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
def lang_kb():
    return InlineKeyboardMarkup([[InlineKeyboardButton("Arabic | English", callback_data="lang")]])
async def start(u, c):
    uid = str(u.effective_user.id)
    txt = T(uid, "Welcome to your cinema world", "Welcome to your cinema world")
    txt2 = T(uid, "Send a series name", "Send a series name")
    msg = B(f"{txt}\n\n{txt2}")
    await u.message.reply_text(msg, parse_mode="HTML", reply_markup=lang_kb())
    async def search(u, c):
    uid = str(u.effective_user.id)
    q = u.message.text
    lang = "ar" if L(uid) == "ar" else "en"
    r = requests.get(f"{TMDB}/search/tv", params={"api_key": TMDB_KEY, "language": lang, "query": q}).json().get("results", [])
    if not r:
        await u.message.reply_text(B(T(uid, "Nothing found", "Nothing found")), parse_mode="HTML")
        return
    s = r[0]
    sid = str(s["id"])
    title = s.get("name")
    d = requests.get(f"{TMDB}/tv/{sid}", params={"api_key": TMDB_KEY, "language": lang}).json()
    total = d.get("number_of_episodes", 0)
    seasons = d.get("number_of_seasons", 0)
    ov = s.get("overview", "")[:250]
    add = T(uid, "Add to my list", "Add to my list")
    seas_t = T(uid, "Seasons", "Seasons")
    ep_t = T(uid, "Episodes", "Episodes")
    cap = B(f"{title}\n\nRating: {s.get('vote_average')} | {seasons} {seas_t} | {total} {ep_t}\n\n{ov}")
    kb = [[InlineKeyboardButton(add, callback_data=f"add|{sid}|{title}|{total}")], [InlineKeyboardButton("Arabic | English", callback_data="lang")]]
    photo = s.get("poster_path")
    if photo:
        await u.message.reply_photo(f"https://image.tmdb.org/t/p/w500{photo}", caption=cap, parse_mode="HTML", reply_markup=InlineKeyboardMarkup(kb))
    else:
        await u.message.reply_text(cap, parse_mode="HTML", reply_markup=InlineKeyboardMarkup(kb))
async def mylist_cmd(u, c):
    uid = str(u.effective_user.id)
    data = load().get(uid, {})
    if not data:
        await u.message.reply_text(B(T(uid, "Your list is empty", "Your list is empty")), parse_mode="HTML")
        return
    txt = ""
    for sid, v in data.items():
        txt += f"{v['title']} - {v['watched']}/{v['total']}\n"
    await u.message.reply_text(B(T(uid, "My List", "My List") + "\n\n" + txt), parse_mode="HTML")
    async def alert_cmd(u, c):
    uid = str(u.effective_user.id)
    if not c.args:
        await u.message.reply_text("Usage: /alert Series Name\nExample: /alert Breaking Bad", parse_mode="HTML")
        return
    name = " ".join(c.args)
    a = load_a()
    a.setdefault(uid, [])
    if name not in a[uid]:
        a[uid].append(name)
        save_a(a)
    await u.message.reply_text(f"Alert set for: <b>{name}</b>\nYou will be notified when a new episode is out.", parse_mode="HTML")
async def alerts_cmd(u, c):
    uid = str(u.effective_user.id)
    a = load_a().get(uid, [])
    if not a:
        await u.message.reply_text("You have no alerts.", parse_mode="HTML")
        return
    txt = "Your alerts:\n\n" + "\n".join(a)
    await u.message.reply_text(txt, parse_mode="HTML")
async def buttons(u, c):
    q = u.callback_query
    await q.answer()
    uid = str(q.from_user.id)
    data = q.data
    if data == "lang":
        lang = load_l()
        lang[str(uid)] = "en" if lang.get(str(uid), "ar") == "ar" else "ar"
        save_l(lang)
        await (q.edit_message_caption if q.message.photo else q.edit_message_text)(B(T(uid, "Language changed", "Language changed")), parse_mode="HTML", reply_markup=lang_kb())
        return
    if data.startswith("add|"):
        _, sid, title, total = data.split("|", 3)
        d = load()
        d.setdefault(uid, {})
        if sid in d[uid]:
            txt = T(uid, "Already in your list", "Already in your list")
        else:
            d[uid][sid] = {"title": title, "watched": 0, "total": int(total)}
            save(d)
            txt = T(uid, "Added to your list", "Added to your list")
        await (q.edit_message_caption if q.message.photo else q.edit_message_text)(B(txt), parse_mode="HTML")
        return
def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("mylist", mylist_cmd))
    app.add_handler(CommandHandler("alert", alert_cmd))
    app.add_handler(CommandHandler("alerts", alerts_cmd))
    app.add_handler(CallbackQueryHandler(buttons))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, search))
    app.run_polling()
if __name__ == "__main__":
    main()
