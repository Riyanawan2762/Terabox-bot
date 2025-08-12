from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import requests

BOT_TOKEN = "7688152226:AAGoPW_ZsDFKl3n2cTdkthwPUWzfvkynWMA"
API_BASE = "https://ashlynn.serv00.net/Ashlynnterabox.php/?url="

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Mujhe Terabox ka link bhejo, main tumhe video dunga.")

async def handle_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    link = update.message.text.strip()
    await update.message.reply_text("Link process ho raha hai... ⏳")
    
    try:
        r = requests.get(API_BASE + link).json()
        if r.get("status") != "success":
            await update.message.reply_text("Video fetch nahi ho paayi. Link check karo.")
            return
        title = r.get("title")
        direct_link = r.get("direct_link")
        await update.message.reply_text(f"🎬 {title}\n⬇ Download link: {direct_link}")
    except Exception as e:
        await update.message.reply_text(f"Error: {str(e)}")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_link))

app.run_polling()