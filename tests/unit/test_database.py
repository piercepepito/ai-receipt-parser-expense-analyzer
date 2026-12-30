import pytest
from unittest.mock import MagicMock, patch

from sqlalchemy.exc import DatabaseError, DBAPIError

import random

from app.services.image_receipts import upload_receipt_image

class TestUploadReceiptImage:
    @patch("app.services.image_receipts.Session")
    def test_database_error(self, mock_session, valid_image_data):
        image_data = random.choice(valid_image_data)
        image_bytes = image_data.encode("utf-8")
        
        mock_session.commit.side_effect=DatabaseError(
            statement="SELECT * FROM receipts",
            params=None,
            orig=None
        )

        with pytest.raises(DatabaseError):
            upload_receipt_image(session=mock_session,
                                image=image_bytes)

        mock_session.refresh.assert_not_called()
        mock_session.rollback.assert_called_once_with()

    @patch("app.services.image_receipts.Session")
    def test_dbapierror(self, mock_session, valid_image_data):
        image_data = random.choice(valid_image_data)
        image_bytes = image_data.encode("utf-8")

        mock_session.commit.side_effect = DBAPIError(
            statement="SELECT * FROM receipts",
            params=None,
            orig=None
        )

        with pytest.raises(DBAPIError):
            upload_receipt_image(session=mock_session,
                                 image=image_bytes)

        mock_session.refresh.assert_not_called()
        mock_session.rollback.assert_called_once_with()