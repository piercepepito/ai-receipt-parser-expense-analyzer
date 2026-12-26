from PIL import Image, UnidentifiedImageError
from pillow_heif import register_heif_opener
import numpy as np

from io import BytesIO

from opentelemetry import trace
from observability.metrics import image_processing_metrics
import logging

tracer=trace.get_tracer("image-preprocessing.loader")
logger = logging.getLogger(__name__)

register_heif_opener()


def image_convert_array(image: Image.Image) -> np.ndarray:
    """
    Converts Pillow Image object into a numpy array suitable for image preprocessing

    Args:
        image: a Pillow object
    Returns:
        np.ndarray: a numpy object that represents the original image file
    """
    try:
        with tracer.start_as_current_span("image-conversion-nparray"):
            logger.info("Attempting to convert Pillow image into numpy array")

            if not isinstance(image, Image.Image):
                raise TypeError("Expected to be a Pillow Image Object")
            
            image_array = np.array(image)

            logger.info("Succesfully converted Pillow object to numpy array")
            return image_array
    
    except MemoryError as e:
        logger.exception("Insufficient memory to convert image into an array")
        raise

def heic_convert_jpg(image_byte: BytesIO) -> BytesIO:
    """
    Converts an HEIC/HEIF format into jpg then returns a BytesIO object
    """
    try:
        logging.info("Attempting to convert HEIC/HEIF into JPEG file")
        with Image.open(image_byte) as image:
            jpg_buffer = BytesIO()

            image.convert(mode="RGB")

            image.save(fp=jpg_buffer, format="JPEG", quality=95)

            jpg_buffer.seek(0)

            logging.info("Succesfully converted file to JPEG and turned to BytesIO Object")
            return jpg_buffer
        
    except (UnidentifiedImageError, Exception) as e:
        logging.exception("An unexpected error occured while trying to convert HEIC/HEIF file to JPEG")
        raise