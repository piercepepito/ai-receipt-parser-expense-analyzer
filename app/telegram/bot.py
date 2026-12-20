import logging
from telegram import Update
from telegram.ext import ApplicationBuilder

from app.telegram.handlers import command, messages

from observability.tracing import configure_tracing

from dotenv import load_dotenv
import os
load_dotenv()
TELEGRAM_TOKEN=os.getenv("TELEGRAM_BOT_TOKEN")

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

if __name__ == '__main__':
    configure_tracing()
    
    application = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    
    application.add_handler(command.start_handler)
    application.add_handler(messages.echo_handler)
    application.add_handler(messages.photo_upload_handler)
    
    application.run_polling()