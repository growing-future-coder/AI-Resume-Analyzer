"""PDF text extraction helpers."""

from __future__ import annotations

from pathlib import Path

from pypdf import PdfReader


class PDFParseError(RuntimeError):
    """Raised when a PDF cannot be parsed."""


def extract_text_from_pdf(file_path: str | Path) -> str:
    """Extract concatenated text from all pages in a PDF.

    Args:
        file_path: Path to the PDF resume.

    Returns:
        Extracted plain text.

    Raises:
        FileNotFoundError: When file does not exist.
        PDFParseError: For malformed PDFs or empty text.
    """
    path = Path(file_path)
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"PDF 文件不存在: {path}")

    try:
        reader = PdfReader(str(path))
        chunks: list[str] = []
        for page in reader.pages:
            page_text = page.extract_text() or ""
            if page_text.strip():
                chunks.append(page_text.strip())

        result = "\n\n".join(chunks).strip()
        if not result:
            raise PDFParseError("PDF 解析成功，但未提取到可用文本。")
        return result
    except PDFParseError:
        raise
    except Exception as exc:  # noqa: BLE001
        raise PDFParseError(f"解析 PDF 失败: {exc}") from exc
