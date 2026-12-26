from prometheus_client import Counter, Histogram

pages_processed = Counter(
    name="pages-processed",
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
    name="receipt-extraction",
    documentation="Total amount of time receipt information was extracted"
)