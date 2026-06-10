from pdf2image import convert_from_path
import pytesseract

# Set Tesseract path (IMPORTANT)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Convert PDF to images
pages = convert_from_path(
    "paper.pdf",
    poppler_path=r"C:\poppler\Library\bin"
)

# Extract text
text = ""
for page in pages:
    text += pytesseract.image_to_string(page)

# Print output
print(text[:1000])  # first 1000 characters