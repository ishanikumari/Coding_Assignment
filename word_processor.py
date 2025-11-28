from io import BytesIO

from docx import Document
from docx.enum.text import WD_COLOR_INDEX


def process_word(file_bytes: bytes, search_text: str):
    """Search text in a Word document and highlight matching runs.

    Exact rectangular bounding boxes are not trivial in .docx, so we use
    a visible highlight to approximate the effect for assignment purposes.
    """
    search_lower = search_text.lower()

    doc = Document(BytesIO(file_bytes))

    for para in doc.paragraphs:
        for run in para.runs:
            text = run.text
            if text and search_lower in text.lower():
                run.font.highlight_color = WD_COLOR_INDEX.YELLOW

    out_stream = BytesIO()
    doc.save(out_stream)
    return out_stream.getvalue(), "highlighted_output.docx", (
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )
