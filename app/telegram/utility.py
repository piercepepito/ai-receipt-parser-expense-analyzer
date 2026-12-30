from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from app.schemas.receipt_extract_schema import ReceiptExtract

def receipt_extraction_confirmation():
    """"""
    keyboard_confirmation = [
        [
        InlineKeyboardButton("Confirm", callback_data="confirm"),
        InlineKeyboardButton("Reject", callback_data="reject")
        ]
    ]

    return InlineKeyboardMarkup(keyboard_confirmation)

def format_receipt_information(receipt_info: ReceiptExtract) -> str:

    receipt_message = f"""
        <b>Store Name:</b>{receipt_info.store_name}
        <b>Purchase Date:</b>{receipt_info.purchase_date}

    <pre>
        Item Name      Qty    Price
        ----------------------------
        """

    for item in receipt_info.items:
        item_message = (
            f"{item.item_name:20}"
            f"{item.quantity:>3} "
            f"{item.item_price:>9.2f}\n"
        )

        receipt_message += item_message

    receipt_message += "</pre>"

    return receipt_message