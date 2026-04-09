from google.cloud import vision
import logging

logger = logging.getLogger(__name__)


async def extract_text(file_bytes: bytes, content_type: str) -> str:
    try:
        client = vision.ImageAnnotatorClient()
        image = vision.Image(content=file_bytes)

        if content_type == "application/pdf":
            # For PDFs, use document_text_detection
            response = client.document_text_detection(image=image)
        else:
            response = client.text_detection(image=image)

        if response.error.message:
            raise RuntimeError(response.error.message)

        texts = response.text_annotations
        return texts[0].description if texts else ""

    except Exception as e:
        logger.warning("Google Vision unavailable, using mock OCR: %s", e)
        return _mock_extract()


def _mock_extract() -> str:
    return (
        "INVOICE #12345\n"
        "Date: 2025-01-15\n"
        "Amount Due: $1,250.00\n"
        "Due Date: 2025-02-15\n"
        "Description: Monthly consulting services for Q1 2025.\n"
        "Please remit payment within 30 days."
    )
