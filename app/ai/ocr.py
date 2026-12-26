import httpx

from PIL import Image

import config
from pathlib import Path
from io import BytesIO

from app import exceptions

from app.image_processing import conversion

from dotenv import load_dotenv
import os
load_dotenv()
DEEPSEEK_KEY = os.getenv("DEEPSEEK_API_KEY")

import logging
from opentelemetry import trace
from observability import tracing
from observability.metrics import ocr_metrics
import time

tracer = trace.get_tracer("receipt-parser")
logger = logging.getLogger(__name__)

def _prepare_image(image_byte: BytesIO) -> BytesIO:
    """
    converts an HEIC/HEIF file to jpg then return to a BytesIO object

    Args:
        image_bytes: the uploaded image from telegram in BytesIO
    """
    with Image.open(image_byte) as image:
        image_format=image.format

    if image_format in ["HEIC", "HEIF"]:
        return conversion.heic_convert_jpg(image_byte=image_byte)

    return image_byte

async def deepseek_ocr_receipt_analyzer(image_byte: BytesIO) -> str:
    """
    Sends a POST request to Deepseek for OCR information extraction.

    Args:
        image_byte: the uploaded image from telegram in BytesIO
    Returns:
        - a string containing all the text content inside the receipt
    """
    with tracer.start_as_current_span("receipt-text-extraction"):
        #add in file type and image size into tracing
        trace_id = tracing.get_current_trace_id()
        logger.info(f"Trace ID: {trace_id} | Extracting receipt information")

        url=config.ocr_url
        headers = {"Authorization": f"Bearer {DEEPSEEK_KEY}"}
        data = {"purpose" : "text_recognition"}  

        #image_name = os.path.basename(image_path)
        image_name="receipt.jpg"

        try:
            async with httpx.AsyncClient(timeout=config.ocr_timeout) as client:
                with _prepare_image(image_byte=image_byte) as image:
                    file_transfer = {"file":(image_name, image, "image/jpeg")}
                    
                    start = time.perf_counter()

                    response = await client.post(
                        url=url,
                        headers=headers,
                        data=data,
                        files=file_transfer
                    )

                    response.raise_for_status()
        
        except httpx.HTTPStatusError as e:
            ocr_metrics.ocr_text_extraction.labels(status="fail").inc()
            logger.exception(f"""
                Trace ID: {trace_id} \n
                Status Code: {response.status_code} \n
                Error: {response.text} \n
                DeepSeek OCR returned an unsuccsesful ocr response.
                """)
            raise

        except httpx.RequestError as e:
            logger.error(f"Trace ID: {trace_id} | Unable to communicate with Deepseek API")
            ocr_metrics.ocr_text_extraction.labels(status="fail").inc()
            raise

        finally:
            end = time.perf_counter()
            ocr_execute_duration = end-start
            ocr_metrics.ocr_extraction_duration.observe(ocr_execute_duration)

        #computing metrics
        result = response.json()

        extracted_receipt = ""
        for pages in result["pages"]:
            extracted_receipt += "\n"+ pages["text"]

        if "error" in result:
            ocr_metrics.ocr_text_extraction.labels(status="fail").inc()

            logger.exception(f"Trace ID: {trace_id} | Unsuitable file format while using Deepseek OCR")
            
            raise exceptions.DeepSeekOCRError(
                result["error"]["message"]
            )

        page_count = result["page_count"]
        cost = result["page_count"]*config.ocr_price

        ocr_metrics.pages_processed.inc(page_count)
        ocr_metrics.ocr_cost.inc(cost)
        ocr_metrics.ocr_text_extraction.labels(status="success").inc()
        
        logger.info("Successfully extracted receipt information")

        return extracted_receipt