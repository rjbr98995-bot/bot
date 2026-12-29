import os
from dotenv import load_dotenv
load_dotenv()
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters
from utils import L, T, B
from search import search, lang_kb
from mylist import mylist_cmd
from alert import alert_cmd, alerts_cmd
from buttons import buttons

TOKEN = os.getenv("BOT_TOKEN")

async def start(u, c):
    uid = str(u.effective_user.id)
    txt = T(uid, "اهلا بيك في عالمك السينمائي", "Welcome to your cinema world")
    txt2 = T(uid, "ابعت اسم مسلسل", "Send a series name")
    msg = B(f"{txt}\n\n{txt2}")
    await u.message.reply_text(msg, parse_mode="HTML", reply_markup=lang_kb())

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
