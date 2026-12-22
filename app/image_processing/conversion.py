from PIL import Image
import numpy as np

from opentelemetry import trace
from observability import metrics
import logging

tracer=trace.get_tracer("image-preprocessing.loader")
logger = logging.getLogger(__name__)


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