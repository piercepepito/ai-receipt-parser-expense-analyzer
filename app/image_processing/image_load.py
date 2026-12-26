from PIL import Image, UnidentifiedImageError
from pillow_heif import register_heif_opener

import numpy as np

#observability
import logging
from opentelemetry import trace
from observability.metrics import image_processing_metrics

logger = logging.getLogger(__name__)
tracer=trace.get_tracer("image-preprocessing.loader")

register_heif_opener()

def load_image(image_dir: str) -> Image.Image:
    """
    Load the image from Telegram and converts it into a numpy array siutable for preprocessing
    which is done through OpenCV
    
    Args:
        image_dir: the directory where the image is being saved at
    Returns:
        np.array: a numpy array which represents the entire image file
    """
    try:
        with tracer.start_as_current_span("image-load"):
            span = trace.get_current_span()
            
            logger.info("Converting image file into an array for preprocessing")
            
            image = Image.open(image_dir)
            span.set_attribute("image.format", image.format or "unknown")

            image.load()
            
            image_processing_metrics.image_loading.labels(status="success").inc()
            logger.info("Succesfully converted image into an array")
            return image
    
    except UnidentifiedImageError as e:
        image_processing_metrics.image_loading.labels(status="failed").inc()
        logger.exception("Unable to identify the image")
        raise 

    except Image.DecompressionBombError as e:
        image_processing_metrics.image_loading.labels(status="failed").inc()
        logger.exception("File foes past the safety limit")
        raise

    except OSError as e:
        image_processing_metrics.image_loading.labels(status="failed").inc()
        logger.exception("Unable to find the file and load the image")
        raise
    
    except Exception as e: 
        image_processing_metrics.image_loading.labels(status="failed").inc()
        logger.exception("An unexpected error occured while trying to load the image file")
        raise 

