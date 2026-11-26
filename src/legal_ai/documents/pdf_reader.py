from pathlib import Path
from pypdf import PdfReader

def extract_text_from_pdf(file_Path : str) -> str:
    #input type : str, return type: str

    path = Path(file_Path) # path object

    if not path.exists() :
       raise FileNotFoundError(f"PDF-Datei nicht gefunden: {file_Path}")
       # f-string
    
    reader = PdfReader(path)

    texts = []

    for page in reader.pages :
        page_text = page.extract_text()
        if page_text :
            texts.append(page_text)

    return "\n".join(texts)        


