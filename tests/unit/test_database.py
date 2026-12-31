import pytest
from unittest.mock import MagicMock, patch

from app.schemas.receipt_extract_schema import ReceiptExtract

from sqlalchemy.exc import DatabaseError, DBAPIError

import random

from uuid import UUID, uuid4

from app.services.image_receipts import (upload_receipt_image, 
                                         upload_receipt_information,
                                         upload_receipt_general_info)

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

class TestUploadReceiptGeneral:
    @patch("app.services.image_receipts.Session")
    def test_db_error(self, mock_session, general_receipt_info):
        image_receipt = uuid4()

        mock_session.commit.side_effect = DatabaseError(
            statement="SELECT * FROM receipts",
            params=None,
            orig=None
        )

        with pytest.raises(DatabaseError):
            upload_receipt_general_info(session=mock_session,
                                        image_receipt_id=image_receipt,
                                        receipt_data=general_receipt_info)

        mock_session.refresh.assert_not_called()
        mock_session.add.assert_called_once()
        mock_session.rollback.assert_called_once()

    @patch("app.services.image_receipts.Session")
    def test_database_error(self, mock_session, general_receipt_info):
        image_receipt = uuid4()

        mock_session.commit.side_effect = DBAPIError(
            statement="SELECT * FROM receipts",
            params=None,
            orig=None
        )

        with pytest.raises(DBAPIError):
            upload_receipt_general_info(session=mock_session,
                                        image_receipt_id=image_receipt,
                                        receipt_data=general_receipt_info)

class TestUploadReceiptInfo:
    @patch("app.services.image_receipts.Session")
    def test_database_error(self, mock_session, receipt_item_information):
        mock_id = uuid4()

        mock_session.commit.side_effect = DatabaseError(
                        statement="SELECT * FROM receipts",
                        params=None,
                        orig=None
                    )

        with pytest.raises(DatabaseError):
            upload_receipt_information(session=mock_session,
                                       receipt_id = mock_id,
                                       items=receipt_item_information)

    @patch("app.services.image_receipts.Session")
    def test_dbapi_error(self, mock_session, receipt_item_information):
        mock_id = uuid4()

        mock_session.commit.side_effect = DBAPIError(
                        statement="SELECT * FROM receipts",
                        params=None,
                        orig=None
                    )

        with pytest.raises(DBAPIError):
            upload_receipt_information(session=mock_session,
                                       receipt_id = mock_id,
                                       items=receipt_item_information)