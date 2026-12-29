from telegram.error import BadRequest
from utils import load, save, load_l, save_l, T, B
from search import lang_kb

async def buttons(u, c):
    q = u.callback_query
    await q.answer()
    uid = str(q.from_user.id)
    data = q.data
    if data == "lang":
        lang = load_l()
        lang[str(uid)] = "en" if lang.get(str(uid), "ar") == "ar" else "ar"
        save_l(lang)
        try:
            await (q.edit_message_caption if q.message.photo else q.edit_message_text)(B(T(uid, "تم تغيير اللغة", "Language changed")), parse_mode="HTML", reply_markup=lang_kb())
        except BadRequest:
            pass
        return
    if data.startswith("add|"):
        _, sid, title, total = data.split("|", 3)
        d = load()
        d.setdefault(uid, {})
        if sid in d[uid]:
            txt = T(uid, "موجودة قبل كده", "Already in your list")
        else:
            d[uid][sid] = {"title": title, "watched": 0, "total": int(total)}
            save(d)
            txt = T(uid, "اتضافت لقايمتك", "Added to your list")
        try:
            await (q.edit_message_caption if q.message.photo else q.edit_message_text)(B(txt), parse_mode="HTML")
        except BadRequest:
            pass
        return
