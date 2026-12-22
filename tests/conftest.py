import pytest

import glob

@pytest.fixture
def valid_image_data():
    image_dir_heic = glob.glob("tests/assets/receipts/heic/*.HEIC")
    image_dir_jpg = glob.glob("tests/assets/receipts/jpeg/*.jpg")

    return image_dir_heic + image_dir_jpg