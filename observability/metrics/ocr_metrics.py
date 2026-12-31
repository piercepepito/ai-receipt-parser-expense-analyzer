from prometheus_client import Counter, Histogram

#ocr text extraction
pages_processed = Counter(
    name="pages-processed-count",
    documentation = "total number of pages processed"
)

ocr_cost = Counter(
    name="ocr-extraction-cost",
    documentation="the price for extracting information for the receipt"
)

ocr_text_extraction = Counter(
    name="ocr-text-extraction-count",
    documentation="the number of times text extraction has been done",
    labelnames=["status"]
)


ocr_extraction_duration = Histogram(
    name="ocr-receipt-extraction-duration",
    documentation="Total amount of time receipt information was extracted"
)

#receipt information extraction
receipt_data_extraction = Counter(
    name="receipt-info-extraction-count",
    documentation="total times deepseek llm used for receipt info extraction",
    labelnames=["status"]
)

receipt_data_tokens = Counter(
    name="receipt-info-llm-token",
    documentation="llm tokens used for receipt infor extraction",
    labelnames=["token_type"]
)

receipt_extraction_duration = Histogram(
    name="receipt-extraction-duration",
    documentation="total amount in seconds on how long an llm call receipt info extraction lasts"
)