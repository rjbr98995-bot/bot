from utils import load_a, save_a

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
