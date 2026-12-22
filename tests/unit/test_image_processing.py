import pytest
from unittest.mock import Mock, patch

from app.image_processing import image_load

from PIL import Image, UnidentifiedImageError

import glob

class TestImageLoading:
    """
    Tests the load_image function from app.image_processing.image_load.py
    """
    def test_valid_input(self):
        image_dir_heic = glob.glob("tests/assets/receipts/heic/*.HEIC")
        image_dir_jpg = glob.glob("tests/assets/receipts/jpeg/*.jpg")

        image_dirs = image_dir_heic + image_dir_jpg

        for image_dir in image_dirs:
            result = image_load.load_image(image_dir=image_dir)

            assert isinstance(result, Image.Image)

    @patch("app.image_processing.image_load.Image")
    def test_unidntified_image(self, mock_image):
        mock_image.open.side_effect = UnidentifiedImageError()
        image_dir = "a random string"

        with pytest.raises(UnidentifiedImageError):
            image_load.load_image(image_dir=image_dir)

    @patch("app.image_processing.image_load.Image.open")
    def test_decompression_error(self, mock_image):
        mock_image.side_effect = Image.DecompressionBombError()
        image_dir = "a random string"

        with pytest.raises(Image.DecompressionBombError):
            image_load.load_image(image_dir=image_dir)

    def test_os_error(self):
        image_dir = "some bullshit directory"

        with pytest.raises(OSError):
            image_load.load_image(image_dir=image_dir)