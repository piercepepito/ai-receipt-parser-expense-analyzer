import logging

#logging
logging_level = logging.INFO

#metrics - prometheus
prometheus_metrics_port=8000

"""
deepseek api
"""
ocr_price=0.225/1_000
ocr_timeout=180
ocr_url = "https://api.deepseek.com/v1/tools/ocr"

"""
Tracer Names
"""

"""
Span Names
"""

"""
for detecting the corners of a receipt
"""
#gaussian blur
kernel_size = (9,9) #for phone images should be 7 or 9

#edge - the threshold1:threshold2 ratio should 1:2 or 1:3
lower_threshold = 50
higher_threshold = 150

#polygon of contour
epsilon_constant=0.02

#area
min_receipt_area_pct = 0.2
min_receipt_area = 1_000_000