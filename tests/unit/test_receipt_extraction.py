import pytest

from unittest.mock import Mock, patch, AsyncMock

from app.ai.receipt_analysis import receipt_extraction
from app.schemas import receipt_extract_schema

import httpx

from pydantic import ValidationError
from langchain_core.exceptions import OutputParserException
from openai import APITimeoutError

class TestReceiptExtraction:
    @pytest.mark.asyncio
    @patch("app.ai.receipt_analysis.receipt_extraction.receipt_extraction_chain",
           new_callable=AsyncMock)
    async def test_valid_input(self, extraction_chain_mock, ocr_text_sample):
        extraction_chain_mock.ainvoke.return_value = "This is a sample output"
        
        result = await receipt_extraction.extract_receipt_details(ocr_text=ocr_text_sample)

        assert isinstance(result, str)

    @pytest.mark.asyncio
    @patch("app.ai.receipt_analysis.receipt_extraction.receipt_extraction_chain",
           new_callable=AsyncMock)
    async def test_validation_error(self, extraction_chain_mock, ocr_text_sample):
        with pytest.raises(ValidationError) as exc:
            receipt_extract_schema.ReceiptExtract.model_validate(ocr_text_sample)

        extraction_chain_mock.ainvoke.side_effect = exc.value

        with pytest.raises(ValidationError) as e:
            await receipt_extraction.extract_receipt_details(ocr_text=ocr_text_sample)

    @pytest.mark.asyncio
    @patch("app.ai.receipt_analysis.receipt_extraction.receipt_extraction_chain",
           new_callable=AsyncMock)
    async def test_output_parser_exception(self, extraction_chain_mock, ocr_text_sample):
        extraction_chain_mock.ainvoke.side_effect = OutputParserException(
            error="Unable to parse receipt information data"
        )

        with pytest.raises(OutputParserException):
            await receipt_extraction.extract_receipt_details(ocr_text=ocr_text_sample)

    @pytest.mark.asyncio
    @patch("app.ai.receipt_analysis.receipt_extraction.receipt_extraction_chain",
           new_callable=AsyncMock)
    async def test_timeout_exception(self, extraction_chain_mock, ocr_text_sample):
        mock_request=httpx.Request(
            method="POST",
            url="https://api.deepseek.com"
        )
        
        extraction_chain_mock.ainvoke.side_effect = APITimeoutError(
            request=mock_request
        )

        with pytest.raises(APITimeoutError):
            await receipt_extraction.extract_receipt_details(ocr_text=ocr_text_sample)

    @pytest.mark.asyncio
    @patch("app.ai.receipt_analysis.receipt_extraction.receipt_extraction_chain",
            new_callable=AsyncMock)
    async def test_general_exception(self, extraction_chain_mock, ocr_text_sample):
        extraction_chain_mock.ainvoke.side_effect = Exception()

        with pytest.raises(Exception):
            await receipt_extraction.extract_receipt_details(ocr_text=ocr_text_sample)
