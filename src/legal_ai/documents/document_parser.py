import re

# returns the sections to classify the textes accurately
# returns a list of section name : context
# separated by separators/bullet points etc

def parse_legal_sections(text: str) -> list[dict[str, str]]:
    pattern = r"(?m)^§\s*(\d+)\s+(.+)$"

    matches = list(re.finditer(pattern, text))

    sections = []

    for index, match in enumerate(matches):
        section_number = match.group(1)
        section_title = match.group(2).strip()

        content_start = match.end()

        if index + 1 < len(matches):
            content_end = matches[index + 1].start()
        else:
            content_end = len(text)

        section_text = text[
            content_start:content_end
        ].strip()

        sections.append({
            "section": f"§ {section_number}",
            "title": section_title,
            "text": section_text
        })

    return sections