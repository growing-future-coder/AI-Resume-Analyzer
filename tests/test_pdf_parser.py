import pytest

from app.pdf_parser import extract_text_from_pdf


def test_extract_text_from_missing_pdf_raises():
    with pytest.raises(FileNotFoundError):
        extract_text_from_pdf("not_found_resume.pdf")
