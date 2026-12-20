from telegram.ext import MessageHandler, ContextTypes, filters
from telegram import Update

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message.text

    await context.bot.send_message(chat_id=update.effective_chat.id, 
                                   text=message) 
    
echo_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), echo)

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo = update.message.photo[-1]

    await update.message.reply_text(
        "I recieved an image!"
    )

photo_upload_handler = MessageHandler(filters.PHOTO, handle_photo)