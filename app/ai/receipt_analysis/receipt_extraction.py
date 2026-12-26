from dotenv import load_dotenv
import os
load_dotenv()
DEEPSEEK_API_KEY=os.getenv("DEEPSEEK_API_KEY")

from langchain_deepseek import ChatDeepSeek
from langchain_core.prompts import ChatPromptTemplate

from app.schemas import receipt_extract_schema
from app.ai.prompts import receipt_prompts

llm = ChatDeepSeek(
    model="deepseek-chat",
    temperature=0,
    max_retries=2
)

structured_llm = llm.with_structured_output(receipt_extract_schema.ReceiptExtract)

prompt = ChatPromptTemplate([
    ("system", receipt_prompts.RECEIPT_EXTRACTION_SYSTEM_PROMPT),
    ("human", "Extract the receipt information from this text extracted from an OCR: \n\n{ocr_text}")
])

receipt_extraction_chain = prompt | structured_llm

async def extract_receipt_details(ocr_text: str) -> receipt_extract_schema.ReceiptExtract:
    receipt_information = await receipt_extraction_chain.ainvoke({
        "ocr_text":ocr_text
    })

    return receipt_information