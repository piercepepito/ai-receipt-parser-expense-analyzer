import pytest

from app.services.image_receipts import (upload_receipt_image, 
                                         upload_receipt_information,
                                         upload_receipt_general_info)

import random

from uuid import UUID
from datetime import datetime

@pytest.mark.integration
def test_upload_receipt(create_session, valid_image_data):
    image = random.choice(valid_image_data)
    image_byte = image.encode("utf-8")

    image_upload = upload_receipt_image(session=create_session,
                                        image=image_byte)

    assert hasattr(image_upload, "id")
    assert isinstance(image_upload.id, UUID)
    
    assert hasattr(image_upload, "receipt_image")
    assert image_upload.receipt_image == image_byte

@pytest.mark.integration
def test_upload_receipt_general_info(create_session,valid_image_data, general_receipt_info):
    image = random.choice(valid_image_data)
    image_byte = image.encode("utf-8")

    image_upload = upload_receipt_image(session=create_session,
                                        image=image_byte)
    image_general_info = upload_receipt_general_info(session=create_session,
                                        image_receipt_id=image_upload.id,
                                        receipt_data=general_receipt_info)

    assert image_general_info.purchase_date == datetime.fromisoformat(general_receipt_info["purchase_date"]).replace(tzinfo=None)
    assert image_general_info.store_name == general_receipt_info["store_name"]

    assert image_general_info.image_id == image_upload.id

@pytest.mark.integration
def test_upload_receipt_items(create_session, valid_image_data, 
                              general_receipt_info, receipt_item_information):
    image = random.choice(valid_image_data)
    image_byte = image.encode("utf-8")

    image_upload = upload_receipt_image(session=create_session,
                                        image=image_byte)
    image_general_info = upload_receipt_general_info(session=create_session,
                                        image_receipt_id=image_upload.id,
                                        receipt_data=general_receipt_info)

    items = upload_receipt_information(session=create_session,
                                       receipt_id=image_general_info.id,
                                       items=receipt_item_information)

    #assertion
    item_reference = receipt_item_information.model_dump()
    assert len(items) == len(item_reference["items"])

