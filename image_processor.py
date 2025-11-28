from io import BytesIO

from PIL import Image, ImageDraw
import pytesseract

# 👉 Adjust this path if Tesseract is installed somewhere else
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def process_image(file_bytes: bytes, search_text: str):
    """Run OCR on the image and draw red boxes around any word that contains the search text."""
    search_text_lower = search_text.lower()

    image = Image.open(BytesIO(file_bytes)).convert("RGB")
    data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)

    draw = ImageDraw.Draw(image)

    n_boxes = len(data["text"])
    for i in range(n_boxes):
        word = data["text"][i]
        if word and search_text_lower in word.lower():
            x, y, w, h = (
                data["left"][i],
                data["top"][i],
                data["width"][i],
                data["height"][i],
            )
            # red, unfilled rectangle
            draw.rectangle([x, y, x + w, y + h], outline="red", width=2)

    output = BytesIO()
    image.save(output, format="PNG")
    return output.getvalue(), "highlighted_output.png", "image/png"
