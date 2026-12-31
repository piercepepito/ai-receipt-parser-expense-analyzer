from telegram import Update
from telegram.ext import ContextTypes

from app.database.db import get_db

from app.services.image_receipts import (upload_receipt_image,
                                         upload_receipt_general_info,
                                         upload_receipt_information)

async def receipt_handle_confirmation(update: Update, 
                                      context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query

    await query.answer()

    if query.data == "confirm":
        #load data for upload
        image = context.user_data["image_receipt"]
        item_list = context.user_data["receipt_item_list"]

        general_receipt_info = {
            "store_name":item_list.store_name,
            "purchase_date":item_list.purchase_date
        }

        await query.edit_message_reply_markup(
            reply_markup=None
        )

        await query.message.reply_text(
            text="Saving receipt information to database.",
        )

        with get_db() as session:
            receipt_image = upload_receipt_image(session=session,
                                                 image=image)
            receipt_data = upload_receipt_general_info(session=session,
                                                       image_receipt_id=receipt_image.id,
                                                       receipt_data=general_receipt_info)
            upload_receipt_information(session=session,
                                       receipt_id=receipt_data.id,
                                       items=item_list)

    if query.data == "reject":
        await query.edit_message_text(
            "Receipt rejected."
        )