import pytest
from unittest.mock import Mock, patch

from app.image_processing import image_load, conversion, preprocessing
from PIL import Image, UnidentifiedImageError
import cv2

from io import BytesIO

import numpy as np
import random

class TestHEICConvertJPEG:
    def test_valid_input(self, valid_image_data):
        heic_dirs = [file_name for file_name in valid_image_data if file_name.lower().endswith((".heic", ".heif"))]
        for image_dir in heic_dirs:
            with open(image_dir, "rb") as image:
                image_byte=BytesIO(image.read())

            image_byte_jpg = conversion.heic_convert_jpg(image_byte=image_byte)

            assert isinstance(image_byte_jpg, BytesIO)

class TestImageLoading:
    """
    Tests the load_image function from app.image_processing.image_load.py
    """
    def test_valid_input(self, valid_image_data):
        image_dirs = valid_image_data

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

class TestFixImageOrientation:
    def test_valid_input(self, valid_image_data):
        for image_dir in valid_image_data:
            image = image_load.load_image(image_dir=image_dir)

            fixed_image_orientation = preprocessing.correct_image_orientation(image)

            assert isinstance(fixed_image_orientation, Image.Image)
            assert fixed_image_orientation.size == image.size
            assert fixed_image_orientation.mode == image.mode

    @patch("app.image_processing.preprocessing.ImageOps")
    def test_orientation_error(self, mock_image_ops, valid_image_data):
        mock_image_ops.exif_transpose.side_effect = Exception()

        image_dir = random.choice(valid_image_data)

        image = image_load.load_image(image_dir=image_dir)

        with pytest.raises(Exception):
            preprocessing.correct_image_orientation(image)

        mock_image_ops.exif_transpose.assert_called_once_with(image)

class TestImageConvertNPArray:
    def test_valid_input(self, valid_image_data):
        for image_dir in valid_image_data:
            image = image_load.load_image(image_dir=image_dir)
            image_array = conversion.image_convert_array(image)

            assert isinstance(image_array, np.ndarray)
            assert image_array.size > 0
            assert image_array.ndim in (2,3) #2=grayscale, 3=colored

    @patch("app.image_processing.conversion.np")
    def test_memory_error(self, mock_np, valid_image_data):
        random_image_dir = random.choice(valid_image_data)
        image = image_load.load_image(random_image_dir)

        mock_np.array.side_effect = MemoryError()

        with pytest.raises(MemoryError):
            conversion.image_convert_array(image)

    def test_type_error(self, valid_image_data):
        picked_image_dir = random.choice(valid_image_data)

        with pytest.raises(TypeError):
            conversion.image_convert_array(picked_image_dir)

class TestImage2Gray:
    def test_valid_input(self, valid_image_data):
        for image_dir in valid_image_data:
            image = image_load.load_image(image_dir=image_dir)
            image_array = conversion.image_convert_array(image=image)

            gray_image = preprocessing.convert_to_grayscale(image_array=image_array)

            assert isinstance(gray_image, np.ndarray)
            assert gray_image.ndim == 2
            assert gray_image.size > 0 
            assert gray_image.shape == image_array.shape[:2]

    def test_invalid_input(self):
        invalid_array = np.array([1,2,3,4,5])

        with pytest.raises(cv2.error) as e:
            preprocessing.convert_to_grayscale(image_array=invalid_array)

class TestImageContrast:
    def test_valid_input(self, valid_image_data):
        for image_dir in valid_image_data:
            image = image_load.load_image(image_dir=image_dir)
            image_array = conversion.image_convert_array(image=image)
            gray_image = preprocessing.convert_to_grayscale(image_array=image_array)

            contrasted_image = preprocessing.enhance_contrast(gray_image=gray_image)

            assert isinstance(contrasted_image, np.ndarray)
            assert contrasted_image.size > 0
            assert contrasted_image.shape == image_array.shape[:2]

    @patch("app.image_processing.preprocessing.cv2.createCLAHE")
    def test_cv2_general_error(self, mock_clahe, valid_image_data):
        #mock data
        image_dir = random.choice(valid_image_data)

        mock_clahe.return_value.apply.side_effect = cv2.error("Simulated cv2 Error")

        image = image_load.load_image(image_dir=image_dir)
        image_array = conversion.image_convert_array(image=image)
        gray_image = preprocessing.convert_to_grayscale(image_array=image_array)

        with pytest.raises(cv2.error) as e:
            preprocessing.enhance_contrast(gray_image=gray_image)        