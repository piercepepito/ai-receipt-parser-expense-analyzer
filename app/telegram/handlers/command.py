from telegram.ext import ContextTypes, CommandHandler
from telegram import Update

from observability.metrics.telegram_metrics import telegram_buttons

import logging
logger = logging.getLogger(__name__)

from opentelemetry import trace
tracer = trace.get_tracer("telegram.handlers")

from observability.tracing import get_current_trace_id

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    with tracer.start_as_current_span("start-command-handler"):
        telegram_buttons.inc()
        trace_id = get_current_trace_id()
        logging.info(f"Trace ID: {trace_id} | A user has clicked on the Telegram start button")
        
        await context.bot.send_message(chat_id=update.effective_chat.id,
                                text="This is KwartaBot! Let me know more about your money needs.")

start_handler = CommandHandler("start", start)