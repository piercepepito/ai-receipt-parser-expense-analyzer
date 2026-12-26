class NoEdgeDetectedError(Exception):
    "Raised when no edges in the image cannot be detected"
    pass

class NoContourFound(Exception):
    "Raised when findcontour doesn't find any contours"
    pass

class MultipleReceiptsFound(Exception):
    "Raised when there is more than a single receipt found in the image"
    pass

class NoReceiptFound(Exception):
    "Raised when no receipt has been found"
    pass

class DeepSeekOCRError(Exception):
    "Raised when the file is not supported by Deepseek OCR"
    pass