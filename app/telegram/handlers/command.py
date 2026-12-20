from telegram.ext import ContextTypes, CommandHandler
from telegram import Update

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id,
                              text="This is KwartaBot! Let me know more about your money needs.")

start_handler = CommandHandler("start", start)