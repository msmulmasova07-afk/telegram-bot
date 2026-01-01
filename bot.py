from telegram import Update
from telegram.ext import
ApplicationBuilder, CommandHandler, ContextTypes
TOKEN = "7257041662:AAFSTzA7DCru2fLUNrz3sEkfMD35s8ez96E"
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
await
update.message.reply_text("Salom! Bot ishlamayapti")
app = ApplicationBuilder().token(TOKEN).build()app.add_handler(CommandHandler("start",start))
print("Bot ishga tushdi...")
app.run_polling()
