from telegram.ext import MessageHandler, ContextTypes, filters
from telegram import Update

#observability
import logging
logger = logging.getLogger(__name__)

from opentelemetry import trace
tracer = trace.get_tracer("telegram.handlers")

from observability.tracing import get_current_trace_id

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    with tracer.start_as_current_span("echo-message"):
        trace_id = get_current_trace_id()
        logger.info(f"Trace ID: {trace_id} | Attempting to respond to user message")

        message = update.message.text

        await context.bot.send_message(chat_id=update.effective_chat.id, 
                                    text=message) 
    
echo_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), echo)

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    with tracer.start_as_current_span("photo-handling"):
        trace_id = get_current_trace_id()
        logging.info(f"Trace ID: {trace_id} | Checking photo sent by user")
        
        photo = update.message.photo[-1]

        await update.message.reply_text(
            "I recieved an image!"
        )

photo_upload_handler = MessageHandler(filters.PHOTO, handle_photo)