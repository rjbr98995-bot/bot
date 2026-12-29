from utils import load, T, B

async def mylist_cmd(u, c):
    uid = str(u.effective_user.id)
    data = load().get(uid, {})
    if not data:
        await u.message.reply_text(B(T(uid, "قايمتك فاضية", "Your list is empty")), parse_mode="HTML")
        return
    txt = ""
    for sid, v in data.items():
        txt += f"{v['title']} - {v['watched']}/{v['total']}\n"
    await u.message.reply_text(B(T(uid, "قايمتي", "My List") + "\n\n" + txt), parse_mode="HTML")
