from io import BytesIO
import fitz  # PyMuPDF


def process_pdf(file_bytes: bytes, search_text: str):
    """Search text in a PDF and draw red, unfilled rectangles around each match."""
    doc = fitz.open(stream=file_bytes, filetype="pdf")

    for page in doc:
        # hit_max=0 means no limit on number of matches
        rects = page.search_for(search_text, hit_max=0)
        for r in rects:
            # red, unfilled rectangle
            page.draw_rect(r, color=(1, 0, 0), width=1)

    output_stream = BytesIO()
    doc.save(output_stream)
    doc.close()

    return output_stream.getvalue(), "highlighted_output.pdf", "application/pdf"
