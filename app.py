import os
from pathlib import Path

from processors.pdf_processor import process_pdf
from processors.image_processor import process_image
from processors.excel_processor import process_excel
from processors.word_processor import process_word


def main():
    print("=== Audit Bounding Box Highlighter (CLI Version) ===\n")

    file_path = input("Enter path to your file (PDF/Excel/Image/Word): ").strip('" ')
    if not os.path.isfile(file_path):
        print("❌ File not found. Check the path and try again.")
        return

    search_text = input("Enter the text to search for: ").strip()
    if not search_text:
        print("❌ Search text cannot be empty.")
        return

    ext = Path(file_path).suffix.lower()
    with open(file_path, "rb") as f:
        data = f.read()

    if ext == ".pdf":
        out_bytes, out_name, _ = process_pdf(data, search_text)
    elif ext in [".png", ".jpg", ".jpeg"]:
        out_bytes, out_name, _ = process_image(data, search_text)
    elif ext == ".xlsx":
        out_bytes, out_name, _ = process_excel(data, search_text)
    elif ext == ".docx":
        out_bytes, out_name, _ = process_word(data, search_text)
    else:
        print("❌ Unsupported file type.")
        return

    out_path = os.path.join(os.path.dirname(file_path), out_name)
    with open(out_path, "wb") as f:
        f.write(out_bytes)

    print(f"\n✅ Done! Output saved as:\n{out_path}")


if __name__ == "__main__":
    main()
