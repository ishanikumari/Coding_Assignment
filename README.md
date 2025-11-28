# Audit Bounding Box Highlighter (CLI)

This is a simple **command-line Python project** for highlighting text in documents
using bounding boxes, suitable for uploading directly to GitHub and for college
auditing / IS assignments.

It supports:

- **PDF** (`.pdf`) – red unfilled rectangles around matches
- **Images** (`.png`, `.jpg`, `.jpeg`) – OCR with Tesseract and red rectangles
- **Excel** (`.xlsx`) – red cell borders for matching cells
- **Word** (`.docx`) – yellow highlight for matching text

The original file is never modified; a **new output file** is created.

## 1. Project structure

```text
audit-bbox-cli/
├── app.py
├── processors/
│   ├── __init__.py
│   ├── pdf_processor.py
│   ├── image_processor.py
│   ├── excel_processor.py
│   └── word_processor.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 2. Prerequisites

- Python 3.10+ (works with 3.14 as well)
- `pip` for installing packages
- **Tesseract OCR** installed (required only for images)

### Install Tesseract on Windows

1. Download the installer from:
   https://github.com/UB-Mannheim/tesseract/wiki
2. Install to the default folder:
   `C:\Program Files\Tesseract-OCR\`
3. (Optional) Add that folder to your system `PATH`.
4. Confirm installation:

   ```bash
   tesseract --version
   ```

If Tesseract is installed in a different folder, edit the path in:

```python
processors/image_processor.py
```

and change:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

to match your system.

## 3. Setup

Clone or download this folder, then in a terminal:

```bash
cd audit-bbox-cli

# (Optional) create and activate a virtual environment
python -m venv venv
venv\Scripts\activate  # on Windows
# source venv/bin/activate  # on macOS / Linux

# Install dependencies
pip install -r requirements.txt
```

## 4. Usage

Run the CLI app:

```bash
python app.py
```

You will be asked for:

1. **Path to file** – e.g.
   `C:\Users\YourName\Desktop\sample.pdf`
2. **Text to search for** – any word or phrase.

The program will:

- Search the file for the text
- Draw bounding boxes / borders / highlights
- Save a new output file next to the original, e.g. `highlighted_output.pdf`

