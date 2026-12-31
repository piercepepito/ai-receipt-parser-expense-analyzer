from telegram.ext import MessageHandler, ContextTypes, filters
from telegram import Update

from io import BytesIO

from app.ai import ocr
from app.ai.receipt_analysis import receipt_extraction
from app.telegram.utility import receipt_extraction_confirmation, format_receipt_information

#observability
import logging
logger = logging.getLogger(__name__)

from opentelemetry import trace
tracer = trace.get_tracer("telegram.handlers")

from observability.tracing import get_current_trace_id
from observability.metrics.telegram_metrics import telegram_received_messages

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    with tracer.start_as_current_span("echo-message"):
        telegram_received_messages.labels(message_type="text").inc()
        trace_id = get_current_trace_id()
        logger.info(f"Trace ID: {trace_id} | Attempting to respond to user message")

        message = update.message.text

        await context.bot.send_message(chat_id=update.effective_chat.id, 
                                    text=message) 
    
echo_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), echo)

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        with tracer.start_as_current_span("photo-handling"):
            telegram_received_messages.labels(message_type="photo").inc()
            trace_id = get_current_trace_id()
            logger.info(f"Trace ID: {trace_id} | Checking photo sent by user")

            photo = update.message.photo[-1]
            
            photo_file = await photo.get_file()
            image_byte_array = await photo_file.download_as_bytearray()
            image_bytes = BytesIO(image_byte_array)

            receipt_text = await ocr.deepseek_ocr_receipt_analyzer(image_bytes)
            receipt_information = await receipt_extraction.extract_receipt_details(ocr_text=receipt_text)
            receipt_information_text = format_receipt_information(receipt_info=receipt_information)

            reply_markup = receipt_extraction_confirmation()

            context.user_data["image_receipt"] = bytes(image_byte_array)
            context.user_data["receipt_item_list"] = receipt_information

            await update.message.reply_text(
                text=f"{receipt_information_text}",
                parse_mode="HTML",
                reply_markup=reply_markup
            )
    except Exception:
        await update.message.reply_text(
                text="Unable to process receipt image. Please take picture again."
            )


photo_upload_handler = MessageHandler(filters.PHOTO, handle_photo)