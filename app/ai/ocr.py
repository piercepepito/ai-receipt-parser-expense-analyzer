import httpx

import config

from app import exceptions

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


async def deepseek_ocr_receipt_analyzer(image_path: str) -> httpx.Response:
    """
    Sends a POST request to Deepseek for OCR information extraction.

    Args:
        image_path
    Returns:
        - an httpx.Response which has attributes to access the status code, and json
    """
    with tracer.start_as_current_span("receipt-text-extraction"):
        #add in file type and image size into tracing
        trace_id = tracing.get_current_trace_id()
        logger.info(f"Trace ID: {trace_id} | Extracting receipt information")

        url=config.ocr_url
        headers = {"Authorization": f"Bearer {DEEPSEEK_KEY}"}
        data = {"purpose" : "text_recognition"}  

        image_name = os.path.basename(image_path)

        try:
            async with httpx.AsyncClient(timeout=config.ocr_timeout) as client:
                with open(image_path, "rb") as image:
                    file_transfer = {"file":(image_name, image)}
                    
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