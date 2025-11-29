from unittest.mock import patch, MagicMock
from src.documents.loader import load_raw_document


@patch("pdfplumber.open")
def test_load_raw_document(mock_pdf_open):
    mock_page1 = MagicMock()
    mock_page1.extract_text.return_value = "Hello world"

    mock_page2 = MagicMock()
    mock_page2.extract_text.return_value = "Second page"

    mock_pdf = MagicMock()
    mock_pdf.pages = [mock_page1, mock_page2]

    mock_pdf_open.return_value.__enter__.return_value = mock_pdf

    result = load_raw_document()

    assert "Hello world" in result
    assert "Second page" in result
    assert result.count("\n") >= 2

    mock_pdf_open.assert_called_once()
