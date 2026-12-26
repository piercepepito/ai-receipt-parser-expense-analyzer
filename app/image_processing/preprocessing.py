import numpy as np

import cv2
from PIL import Image, ImageOps

import logging
from observability import tracing
from observability.metrics import image_processing_metrics
from opentelemetry import trace

logger = logging.getLogger(__name__)
tracer = trace.get_tracer("image-preprocessing.loader")

def enhance_contrast(gray_image: np.ndarray) -> np.ndarray:
    """
    Does a localized contrast of the image using CLAHE algorithm. Input should be the grayscale of the image.
    This improves the contrast of the image for receipt edge detection.

    Args:
        image_array: the array equiavelnt of the image. Precedent should be the grayscale of the image.
    """
    try:
        with tracer.start_as_current_span("image-contrast"):
            trace_id = tracing.get_current_trace_id()
            logger.info(f"Trace ID: {trace_id} | Improve the images contrast")

            clahe = cv2.createCLAHE(
                clipLimit=4,
                tileGridSize=(8, 8)
            )

            enhanced_image = clahe.apply(gray_image)

            image_processing_metrics.image_change_contrast.labels(status="success").inc()
            logger.info("Succesfully changed the contrast of the image")
            return enhanced_image
    
    except MemoryError as e:
        image_processing_metrics.image_change_contrast.labels(status="success").inc()
        logger.exception(f"Trace ID: {trace_id} | Memory full while attempting to change the contrast of the image.")
        raise
    
    except cv2.error as e:
        image_processing_metrics.image_change_contrast.labels(status="success").inc()
        logger.exception(f"Trace ID: {trace_id} | Something is wrong with the image. Please check again.")
        raise

def correct_image_orientation(image: Image.Image) -> Image.Image:
    """
    Fixes the Pillow's image object orientation based on the metadata of the image.

    Args:
        image: a Pillow object
    Returns
        Image.Image: a Pillow object with the proper orientation according to the image's metadata
    """
    try:
        with tracer.start_as_current_span("fix-image-orientation"):
            trace_id = tracing.get_current_trace_id()
            logger.info(f"Trace ID: {trace_id} | Fixing Pillow image's orientation")

            corrected_image = ImageOps.exif_transpose(image)

            image_processing_metrics.image_fix_orientation_count.labels(status="success").inc()
            logger.info("Successful fixing image orientation")
            return corrected_image
    
    except Exception as e:
        image_processing_metrics.image_fix_orientation_count.labels(status="fail").inc()
        logger.exception(f"Trace ID: {trace_id} | An unexpected error occured while attempting to fix image's orientation")
        raise

def convert_to_grayscale(image_array: np.ndarray) -> np.ndarray:
    """
    Root input for image processing comes from a Pillow object and has been converted as numpy array. The ndarray is then
    converted into grayscale

    Args:
        image_array: a numpy array that has been converted from a pillow image object
    """
    try:
        with tracer.start_as_current_span("grayscale-converter"):

            logging.info("Attempting to convert image to grayscale")

            span = trace.get_current_span()
            span.set_attribute("image.input_shape", str(image_array.shape))

            gray_image = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)

            image_processing_metrics.image_grayscale_count.labels(status="success").inc()

            logging.info("Succesfully converted image to grayscale")

            return gray_image
        
    except cv2.error as e:
        image_processing_metrics.image_grayscale_count.labels(status="fail").inc()
        logging.exception("Unable to convert from Pillow image to Grayscale")
        raise