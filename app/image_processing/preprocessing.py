import numpy as np

import cv2

import logging
from observability import metrics
from opentelemetry import trace

logger = logging.getLogger(__name__)
tracer = trace.get_tracer("image-preprocessing.loader")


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

            metrics.image_grayscale_count.labels(status="success").inc()

            logging.info("Succesfully converted image to grayscale")

            return gray_image
        
    except cv2.error as e:
        metrics.image_grayscale_count.labels(status="fail").inc()
        logging.exception("Unable to convert from Pillow image to Grayscale")
        raise