from io import BytesIO

from openpyxl import load_workbook
from openpyxl.styles import Border, Side


def process_excel(file_bytes: bytes, search_text: str):
    """Search text in Excel and give matching cells a thin red border (bounding box)."""
    search_lower = search_text.lower()

    wb = load_workbook(BytesIO(file_bytes))
    thin_red = Side(style="thin", color="FF0000")
    border = Border(left=thin_red, right=thin_red, top=thin_red, bottom=thin_red)

    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for cell in row:
                value = cell.value
                if value is not None and search_lower in str(value).lower():
                    cell.border = border

    output_stream = BytesIO()
    wb.save(output_stream)
    return output_stream.getvalue(), "highlighted_output.xlsx", (
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
