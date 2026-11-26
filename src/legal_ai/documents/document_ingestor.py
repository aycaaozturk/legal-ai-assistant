from src.legal_ai.documents.pdf_reader import extract_text_from_pdf
from src.legal_ai.documents.ocr_reader import extract_text_with_ocr

from pathlib import Path

from src.legal_ai.documents.document_parser import parse_legal_sections
from src.legal_ai.documents.document_chunks import create_section_chunks

def text_is_good_enough(  # determines if text lnng/readable enough to use pdf reader efficiently
    text: str,
    min_characters: int = 100  # simple threshold
) -> bool:

    cleaned_text = text.strip()  # removed empty chars

    return len(cleaned_text) >= min_characters


def ingest_pdf(file_path: str) -> str:

    extracted_text = extract_text_from_pdf(file_path)

    if text_is_good_enough(extracted_text):
        print("Using normal PDF text extraction.")
        return extracted_text

    print("PDF text insufficient. Using OCR.")   # if not enough characters extracted from pdf reader

    ocr_text = extract_text_with_ocr(file_path)

    return ocr_text


def ingest_contract(
    file_path: str,
    document_type: str
) -> list[dict[str, str]]:
    """
    Runs the complete document ingestion pipeline:

    PDF
    -> text extraction / OCR
    -> section parsing
    -> structured contract chunks
    """

    text = ingest_pdf(file_path)

    sections = parse_legal_sections(text)

    document_name = Path(file_path).name

    chunks = create_section_chunks(
        sections=sections,
        document_name=document_name,
        document_type=document_type
    )

    return chunks