from pdf2image import convert_from_path
import pytesseract
import re

# Set paths (adjust if needed)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# STEP 1: OCR
pages = convert_from_path(
    "paper.pdf",
    poppler_path=r"C:\poppler\Library\bin"
)

text = ""
for page in pages:
    text += pytesseract.image_to_string(page)

# STEP 2: Clean text
text = text.replace('\n', ' ')
text = re.sub(r'\s+', ' ', text)

# STEP 3: Split questions (Q1, Q2, etc.)
questions = re.split(r'Q\d+\.', text)

# Remove empty entries
questions = [q.strip() for q in questions if len(q.strip()) > 20]

# STEP 4: Print results
print("\n--- EXTRACTED QUESTIONS ---\n")

for i, q in enumerate(questions, 1):
    print(f"Q{i}: {q[:150]}...\n")