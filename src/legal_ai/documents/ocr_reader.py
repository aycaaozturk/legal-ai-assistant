from pdf2image import convert_from_path
import pytesseract


def extract_text_with_ocr(
    file_path: str,
    language: str = "deu"   #default
) -> str:

    pages = convert_from_path(file_path)  # pdf file -> image

    text_parts = []

    for page in pages:
        page_text = pytesseract.image_to_string(   # turns into string
            page,
            lang=language
        )

        if page_text:
            text_parts.append(page_text)

    return "\n".join(text_parts)