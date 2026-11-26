# this code separates a given text into chunks 
# so that the text can be processed more efficiently

def split_text(
    text: str,               # has to be string and has to be given
    chunk_size: int = 500,  #default args optional
    overlap: int = 50       #optional
) -> list[str]:          # list of chunks

    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start = end - overlap

    return chunks

def split_text_by_paragraph(text: str) -> list[str]:

    paragraphs = text.split("\n\n")  # split with gap 

    chunks = []

    for paragraph in paragraphs:
        paragraph = paragraph.strip()  # cleans whitespace

        if paragraph:  # if not empty
            chunks.append(paragraph)

    return chunks