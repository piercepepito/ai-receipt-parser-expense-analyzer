from dotenv import load_dotenv
import os
load_dotenv()
DEEPSEEK_API_KEY=os.getenv("DEEPSEEK_API_KEY")

import logging
from opentelemetry import trace
from opentelemetry.trace import Status, StatusCode

from langchain_deepseek import ChatDeepSeek
from langchain_core.prompts import ChatPromptTemplate

from openai import APITimeoutError
from pydantic import ValidationError
from langchain_core.exceptions import OutputParserException

from app.schemas import receipt_extract_schema

import yaml
from pathlib import Path

logger = logging.getLogger(__name__)
tracer = trace.get_tracer("receipt-parser")

prompt_path = Path(__file__).parent.parent / "prompts" / "receipt_prompt.yaml"

with open(prompt_path, "r", encoding="utf-8") as prompt:
    receipt_prompt = yaml.safe_load(prompt)

receipt_extract_prompt = receipt_prompt["receipt_extraction"]

llm = ChatDeepSeek(
    model="deepseek-chat",
    temperature=0,
    max_retries=2
)

structured_llm = llm.with_structured_output(receipt_extract_schema.ReceiptExtract, include_raw=True)

prompt = ChatPromptTemplate([
    ("system", receipt_extract_prompt["system"]),
    ("human", receipt_extract_prompt["human"])
])

receipt_extraction_chain = prompt | structured_llm


async def extract_receipt_details(ocr_text: str) -> receipt_extract_schema.ReceiptExtract:
    """
    Extracts required receipt information from the ocr text
    """
    with tracer.start_as_current_span("extract-receipt-info") as span:
        try:
            logger.info("Attempting to extract receipt information")
            response = await receipt_extraction_chain.ainvoke({
                "ocr_text":ocr_text
            })

            llm_error = response["parsing_error"]

            if llm_error is not None:
                raise llm_error

            tokens = response["raw"].usage_metadata or {}
            receipt_information = response["parsed"]

            span.set_attribute(key="llm-input-token" , value=tokens.get("input_tokens", 0))
            span.set_attribute(key="llm-output-token", value=tokens.get("output_tokens", 0))
            span.set_attribute(key="llm-total_token", value=tokens.get("total_tokens", 0))

            logger.info("Succesfully extracted receipt information")
            return receipt_information

        except ValidationError as e:
            span.set_status(Status(StatusCode.ERROR))
            logger.exception("Receipt transaction returned invalid structure data")
            raise
        
        except OutputParserException as e:
            span.set_status(Status(StatusCode.ERROR))
            logger.exception("Failed to parse receipt extraction output")
            raise
        
        except APITimeoutError as e:
            span.set_status(Status(StatusCode.ERROR))
            logger.error("Deepseek API Request Timed Out")
            raise

        except Exception as e:
            span.set_status(Status(StatusCode.ERROR))
            logger.exception("Unexpected error during receipt extraction")
            raise