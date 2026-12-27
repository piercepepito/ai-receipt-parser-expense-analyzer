from dotenv import load_dotenv
import os
load_dotenv()
DEEPSEEK_API_KEY=os.getenv("DEEPSEEK_API_KEY")

from langchain_deepseek import ChatDeepSeek
from langchain_core.prompts import ChatPromptTemplate

from app.schemas import receipt_extract_schema
from app.ai.prompts import receipt_prompts

import yaml
from pathlib import Path

prompt_path = Path(__file__).parent.parent / "prompts" / "receipt_prompt.yaml"

with open(prompt_path, "r", encoding="utf-8") as prompt:
    receipt_prompt = yaml.safe_load(prompt)

receipt_extract_prompt = receipt_prompt["receipt_extraction"]

llm = ChatDeepSeek(
    model="deepseek-chat",
    temperature=0,
    max_retries=2
)

structured_llm = llm.with_structured_output(receipt_extract_schema.ReceiptExtract)

prompt = ChatPromptTemplate([
    ("system", receipt_extract_prompt["system"]),
    ("human", receipt_extract_prompt["human"])
])

receipt_extraction_chain = prompt | structured_llm


async def extract_receipt_details(ocr_text: str) -> receipt_extract_schema.ReceiptExtract:
    """
    Extracts required receipt information from the ocr text
    """
    receipt_information = await receipt_extraction_chain.ainvoke({
        "ocr_text":ocr_text
    })

    return receipt_information