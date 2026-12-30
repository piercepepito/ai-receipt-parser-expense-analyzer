import pytest

from app.services.image_receipts import upload_receipt_image

import random

from uuid import UUID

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
