import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CallbackQueryHandler

from app.telegram.handlers import command, messages, callback

from observability.tracing import configure_tracing
from observability import logging_config
from observability.prometheus import prometheus_config

from dotenv import load_dotenv
import os
load_dotenv()
TELEGRAM_TOKEN=os.getenv("TELEGRAM_BOT_TOKEN")

from prometheus_client import start_http_server

import config

logging_config.logging_config()

if __name__ == '__main__':
    prometheus_config.initialize_prometheus()
    configure_tracing()

    application = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    
    application.add_handler(command.start_handler)
    application.add_handler(messages.echo_handler)
    application.add_handler(messages.photo_upload_handler)
    application.add_handler(CallbackQueryHandler(callback.receipt_handle_confirmation))
    
    application.run_polling()