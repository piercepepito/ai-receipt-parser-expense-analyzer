from telegram import Update
from telegram.ext import ContextTypes, CallbackQueryHandler

async def receipt_handle_confirmation(update: Update, 
                                      context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query

    await query.answer()

    if query.data == "confirm":
        await query.edit_message_reply_markup(
            reply_markup=None
        )

        await query.message.reply_text(
            text="Saving receipt information to database.",
        )
        #do database operation

    if query.data == "reject":
        await query.edit_message_reply_markup(
            reply_markup=None
        )

        await query.edit_message_text(
            "Receipt rejected."
        )