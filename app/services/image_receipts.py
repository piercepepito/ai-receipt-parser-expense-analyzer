from sqlalchemy.orm import Session

from app.database.models import ReceiptImage, Expense, Receipts

from sqlalchemy.exc import DatabaseError, DBAPIError

from app.schemas.receipt_extract_schema import ReceiptExtract, ReceiptGeneralInfo
from uuid import UUID

import logging
logger = logging.getLogger(__name__)

def upload_receipt_image(image: bytes,
                         session: Session) -> ReceiptImage:
    """
    Saving image to supabase Postgres Database
    """
    
    logger.info("Atetmpting to save image receipt to database")
    
    try:
        new_image = ReceiptImage(receipt_image=image)

        session.add(new_image)
        session.commit()

        session.refresh(new_image)

        logger.info("Sucecsfully saved receipt to database")
        return new_image

    except DatabaseError:
        session.rollback()
        logger.exception("Unable to save image to database due to an error")
        raise

    except DBAPIError:
        session.rollback()
        logger.exception("An unexpected error occured while trying to save image receipt to database")
        raise

def upload_receipt_general_info(session: Session,
                               image_receipt_id: UUID,
                               receipt_data: dict) -> Receipts:
    """
    Saves general receipt data to database under Receipts table

    Args:
        session: a SQL Alchemy Session
        image_receipt_id: id from the ReceiptImage table
        receipt_data: receipt data from OCR
    """
    logger.info("Saving general receipt info to database")
    try:
        receipt_data["image_id"] = image_receipt_id
        receipt_general_info = ReceiptGeneralInfo.model_validate(receipt_data)

        new_receipt=Receipts(**receipt_general_info.model_dump())

        session.add(new_receipt)
        session.commit()

        session.refresh(new_receipt)

        logger.info("Succesfully saved receipt information to db")
        return new_receipt

    except DatabaseError:
        session.rollback()
        logger.exception("Unable to save image to database due to an error")
        raise

    except DBAPIError:
        session.rollback()
        logger.exception("An unexpected error occured while trying to upload receipt details to database")
        raise

def upload_receipt_information(session: Session, 
                               receipt_id: UUID,
                               items: ReceiptExtract) -> Expense:
    """
    Does a bulk save of all items bought in a single reciept

    Args:
        session: A SQL Alchemy Session
        receipt_id: the receipt_id made from receipts table
        items: list of all items bought in a single receipt
    """
    logger.info("Loading receipt information to database")
    try:
        items_json = items.model_dump()

        item_list=[]
        for new_item in items_json["items"]:
            new_item["receipt_id"] = receipt_id

            item = Expense(**new_item)
            item_list.append(item)

        session.add_all(item_list)
        session.commit()

        return item_list

    except DatabaseError:
        session.rollback()
        logger.exception("Unable to save image to database due to an error")
        raise

    except DBAPIError:
        session.rollback()
        logger.exception("An unexpected error occured while trying to upload receipt details to database")
        raise