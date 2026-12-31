import pytest

import glob

from app.database.db import get_db

from app.schemas.receipt_extract_schema import ReceiptExtract

@pytest.fixture
def create_session():
    with get_db() as db:
        try:
            yield db
        except:
            db.rollback()
            raise

@pytest.fixture
def receipt_item_information():
    receipt_information = {
    "store_name": "SM SUPERMARKET",
    "purchase_date": "2026-12-30",
    "items": [
        {
            "item_name": "Fresh Milk 1L",
            "quantity": 2,
            "item_price": 95.50
        },
        {
            "item_name": "Gardenia White Bread",
            "quantity": 1,
            "item_price": 78.00
        },
        {
            "item_name": "Large Brown Eggs",
            "quantity": 1,
            "item_price": 125.00
        },
        {
            "item_name": "Lucky Me Pancit Canton",
            "quantity": 5,
            "item_price": 15.50
        },
        {
            "item_name": "Jasmine Rice 5kg",
            "quantity": 1,
            "item_price": 285.00
        },
        {
            "item_name": "Coca-Cola 1.5L",
            "quantity": 2,
            "item_price": 85.00
        }
    ]
    }

    return ReceiptExtract.model_validate(receipt_information)

@pytest.fixture
def general_receipt_info():
    return  {
                "purchase_date": "2026-12-30T14:30:00Z",
                "store_name":"a sample store"
            }

@pytest.fixture
def valid_image_data():
    image_dir_heic = glob.glob("tests/assets/receipts/heic/*.HEIC")
    image_dir_jpg = glob.glob("tests/assets/receipts/jpeg/*.jpg")

    return image_dir_heic + image_dir_jpg

@pytest.fixture
def ocr_text_sample():
    """
    A single example of an OCR receipt
    """
    ocr_text = """
        --CUSTOMER COPY --

        SLB MARKETING INC.

        SHARMAINE'S CAKE AND PASTRIES

        Beacon Avenue Pueblo de Oro

        Business Park, Upper Carmen City of

        Cagayan de Oro Misamis Oriental

        VAT REG TIN: 010-134-413-00001

        PTU#: FP012026-098-0576328-00001

        PTU DATE ISSUED: 01-15-2026

        POS SN: 1000177510028

        MIN: 26011218020480067

        *** SALES INVOICE ***

        4:40 PM

        INV#0000034782

        160.71N

        Dec 18 2026 (Fri)

        TM#0001

        SLICE COM ALMOND SLEIGH!

        Base Price @180.00

        PWD DISCOUNT

        128.57

        0.00

        128.57

        TOTAL

        Less CWT

        CREDIT

        0.00

        128.57

        0.00

        0.00

        0.00

        0.00

        0.00

        128.57

        34782

        1 item(s)

        # CUSTOMER : 1

        CASHIER : VINCENT

        SOLD TO

        ADDRESS

        TIN

        BUSINESS STYLE

        SIGNATURE

        MasterCard

        Credit:

        Card No:

        Card Name:

        Expiry:

        Approval:

        Amount:

        FAKE NAME

        1131

        128.57

        List of PWD : 1

        PWD ID : 14668

        TIN

        NAME

        SIGNATURE

        FAKE NAME

        POS PROVIDED BY:

        10/F BUILDCOMM CENTER SUMILON RD, CEBU

        BUSINESS PARK

        ACC#:0812211728322025102684

        DATE ISSUED:11-13-2025 VALID UNTIL:11-12-2030

        POS VENDUR: NEW DATCHE PHILS. TRADERS CORP.
        """
    return ocr_text