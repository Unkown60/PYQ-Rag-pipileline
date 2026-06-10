r"""
================================================================
  PDF -> Structured Dataset Pipeline v3 (Multimodal Production)

  Features:
  - Two-stage LLM (Clean + Structure)
  - Image extraction + linking
  - Diagram detection
  - Deduplication
  - Full question preservation (no truncation)
  - Validation layer

  Usage:
    python pipeline.py paper.pdf
    python pipeline.py paper.pdf --model mistral
    python pipeline.py paper.pdf --merge
================================================================
"""

import fitz  # PyMuPDF
import pytesseract
from PIL import Image, ImageEnhance
import io
import json
import requests
import sys
import os
import re
import time
import hashlib

# --- CONFIG ---
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "llama3"
OCR_DPI = 300
OUTPUT_FILE = "generated_data.py"
IMAGE_DIR = "extracted_images"

if os.path.exists(TESSERACT_PATH):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
else:
    print("[!] Tesseract not at default path, trying system PATH...")


# ==============================================================
#  STEP 1: OCR + IMAGE EXTRACTION
# ==============================================================
def extract_from_pdf(pdf_path):
    """
    Extract text (via OCR) AND images from PDF.
    Returns: (page_texts: dict[int, str], image_map: dict[int, list[str]])
    """
    print(f"\n[*] Opening: {pdf_path}")
    if not os.path.exists(pdf_path):
        print(f"[X] File not found: {pdf_path}")
        sys.exit(1)

    # Create image output directory
    os.makedirs(IMAGE_DIR, exist_ok=True)

    doc = fitz.open(pdf_path)
    print(f"    Pages: {len(doc)}")

    page_texts = {}     # page_num -> text
    image_map = {}      # page_num -> [filename, ...]
    total_images = 0

    for page_num in range(len(doc)):
        page = doc[page_num]
        pg = page_num + 1  # 1-indexed for display

        # --- TEXT EXTRACTION ---
        text = page.get_text()
        if text and len(text.strip()) > 50:
            print(f"    Page {pg}: Direct text ({len(text)} chars)", end="")
        else:
            print(f"    Page {pg}: OCR...", end=" ")
            mat = fitz.Matrix(OCR_DPI / 72, OCR_DPI / 72)
            pix = page.get_pixmap(matrix=mat)
            img_data = pix.tobytes("png")
            img = Image.open(io.BytesIO(img_data))
            img = img.convert("L")
            img = ImageEnhance.Contrast(img).enhance(1.5)
            img = img.point(lambda x: 0 if x < 140 else 255)
            text = pytesseract.image_to_string(
                img, lang='eng',
                config='--oem 3 --psm 6 -c preserve_interword_spaces=1'
            )
            print(f"({len(text)} chars)", end="")

        page_texts[page_num] = text

        # --- IMAGE EXTRACTION ---
        images_on_page = []
        image_list = page.get_images(full=True)

        for idx, img_info in enumerate(image_list):
            xref = img_info[0]
            try:
                base_image = doc.extract_image(xref)
                img_bytes = base_image["image"]
                img_ext = base_image.get("ext", "png")

                # Skip very small images (likely icons/artifacts)
                pil_img = Image.open(io.BytesIO(img_bytes))
                w, h = pil_img.size
                if w < 50 or h < 50:
                    continue

                filename = f"img_page{pg}_idx{idx}.{img_ext}"
                filepath = os.path.join(IMAGE_DIR, filename)
                with open(filepath, "wb") as f:
                    f.write(img_bytes)

                images_on_page.append(filename)
                total_images += 1
            except Exception:
                continue

        image_map[page_num] = images_on_page
        if images_on_page:
            print(f" + {len(images_on_page)} images")
        else:
            print()

    doc.close()

    print(f"\n    Total: {len(page_texts)} pages, {total_images} images extracted")
    if total_images > 0:
        print(f"    Images saved to: {IMAGE_DIR}/")

    # Save raw OCR
    raw_path = pdf_path.replace(".pdf", "_ocr_raw.txt")
    with open(raw_path, "w", encoding="utf-8") as f:
        for pn in sorted(page_texts.keys()):
            f.write(f"=== PAGE {pn+1} ===\n")
            f.write(page_texts[pn])
            f.write("\n\n")
    print(f"    Raw OCR saved: {raw_path}")

    return page_texts, image_map


# ==============================================================
#  STEP 2: PRE-CLEAN OCR (before LLM)
# ==============================================================

REMOVE_PATTERNS = [
    r'(?i)^\s*instructions?\s*(if\s+any)?',
    r'(?i)^\s*answer\s+(all|any)\s+questions?',
    r'(?i)^\s*open\s+book',
    r'(?i)^\s*closed\s+book',
    r'(?i)^\s*programmable\s+calculator',
    r'(?i)^\s*ref\s*\.?\s*tables?\s+permitted',
    r'(?i)^\s*apply\s+knowledge',
    r'(?i)^\s*course\s+title\s*:',
    r'(?i)^\s*exam\s*type\s*:',
    r'(?i)^\s*school\s*:',
    r'(?i)^\s*page\s+\d+\s*$',
    r'(?i)^\s*Q[O0P]?\s*MAPPING',
    r'(?i)^\s*PO\s+PE?O\s+PSO',
    r'(?i)^\s*BL\]?\s*$',
    r'(?i)^\s*General\s+Instructions',
    r'(?i)^\s*stated\s+as\s+exam',
    r'(?i)^\s*should\s+be\s+clearly',
    r'(?i)^\s*non\s+Programmable',
    r'(?i)^\s*Ref\s+sce',
    r'(?i)^\s*feeno',
    r'(?i)^\s*marr\s+aay',
    r'(?i)^\s*nswer\s+ALL',
    r'(?i)^\s*eral\s+Instructions',
    r'(?i)^\s*---\s*PAGE\s+BREAK',
    r'(?i)^\s*=+\s*PAGE\s+\d+\s*=+',
    r'(?i)^\s*Slot\s*:',
    r'(?i)^\s*Time\s*:',
    r'(?i)^\s*Max\.?\s*Marks?\s*:',
    r'(?i)^\s*Date\s*:',
    r'(?i)^\s*Roll\s*No',
    r'(?i)^\s*Reg\s*\.?\s*No',
    r'(?i)^\s*SENSE\s*$',
]


def pre_clean_ocr(text):
    """Remove noise before sending to LLM."""
    lines = text.split("\n")
    cleaned = []

    for line in lines:
        stripped = line.strip()
        if not stripped:
            if cleaned and cleaned[-1] != "":
                cleaned.append("")
            continue

        skip = False
        for pattern in REMOVE_PATTERNS:
            if re.match(pattern, stripped):
                skip = True
                break
        if skip:
            continue

        if len(stripped) < 3 and not re.search(r'[a-zA-Z0-9]', stripped):
            continue

        letter_count = sum(1 for c in stripped if c.isalpha())
        if len(stripped) > 5 and letter_count / len(stripped) < 0.25:
            continue

        cleaned.append(stripped)

    text = "\n".join(cleaned)
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'[ \t]+', ' ', text)
    return text.strip()


# ==============================================================
#  OLLAMA HELPER
# ==============================================================
def call_ollama(prompt, model=DEFAULT_MODEL):
    """Send prompt to Ollama with retry."""
    for attempt in range(2):
        try:
            response = requests.post(
                OLLAMA_URL,
                json={"model": model, "prompt": prompt, "stream": False},
                timeout=300
            )
            response.raise_for_status()
            return response.json()["response"]
        except requests.exceptions.ConnectionError:
            if attempt == 0:
                print("\n    [!] Connection failed, retrying in 3s...")
                time.sleep(3)
                continue
            print("[X] Cannot connect to Ollama. Run: ollama serve")
            sys.exit(1)
        except requests.exceptions.Timeout:
            print("[X] Ollama timed out (5 min limit).")
            sys.exit(1)
        except Exception as e:
            print(f"[X] Ollama error: {e}")
            sys.exit(1)


# ==============================================================
#  STAGE 1: LLM CLEANING
# ==============================================================
def stage1_clean(ocr_text, model=DEFAULT_MODEL):
    """Extract complete questions from OCR text. No modification."""

    prompt = f"""You are an OCR text cleaner. Extract exam questions from the messy OCR text below.

CRITICAL RULES:
1. Extract EVERY question completely - do NOT truncate or shorten ANY question
2. Fix OCR errors: "$986" -> "8086", "Isrge" -> "large", "Iz" -> "I2", "compliment" -> "complement"
3. If a question has sub-parts (a, b, c), keep them ALL as ONE question
4. Keep ALL numerical values, register contents, memory addresses, assembly code
5. Keep marks notation like (10M) or (10 Marks) or (5M) at the end
6. Remove exam instructions, headers, footers, page numbers
7. Do NOT add answers or explanations
8. Do NOT summarize - keep the FULL original text

IMPORTANT: Some questions are very long (assembly programs, IAS problems, register values).
You MUST preserve them completely. If a question says "Represent 300.5625 in IEEE 32-bit
floating point representation format. Describe each step of conversion." - output the ENTIRE
sentence including "Describe each step of conversion."

Output format - ONLY the cleaned questions, numbered:
Q1. [COMPLETE question text including all parts] (marks if mentioned)
Q2. [COMPLETE question text] (marks if mentioned)
...

OCR TEXT:

{ocr_text}
"""

    print(f"\n[*] Stage 1: Cleaning with {model}...", end=" ")
    start = time.time()
    response = call_ollama(prompt, model)
    print(f"done ({time.time() - start:.1f}s)")
    return response


# ==============================================================
#  STAGE 2: LLM STRUCTURING
# ==============================================================
def stage2_structure(clean_questions, model=DEFAULT_MODEL):
    """Structure clean questions into JSON. No content generation."""

    prompt = f"""You are a STRICT data extraction system. Convert each question below into a JSON object.

ABSOLUTE RULES - VIOLATION IS NOT ACCEPTABLE:
1. Copy the EXACT question text into the "question" field - character for character
2. Do NOT shorten, rephrase, summarize, or truncate ANY question
3. Do NOT generate answers - there is NO answer field
4. Do NOT add information not present in the question
5. If a question ends with specific values or conditions, INCLUDE THEM ALL

OUTPUT: Return ONLY a valid JSON array. No markdown fences. No explanation.

Each object has exactly these fields:
{{
    "question": "EXACT full question text - NEVER truncate",
    "type": "theory OR numerical OR mixed",
    "topic": "Use from this list: Computer Arithmetic, 8086 Architecture, Control Unit, IAS Computer, Number Representation, Processor Organization, Memory Organization, Performance",
    "keywords": ["4-6 specific technical terms from the question"]
}}

TYPE CLASSIFICATION:
- "theory" = explain, describe, discuss, define, compare, list
- "numerical" = calculate, perform, compute, find, solve, convert, represent
- "mixed" = has BOTH theory and numerical parts

KEYWORD RULES:
- Extract specific terms: algorithm names, register names, values, concepts
- Good: ["Booth algorithm", "multiplicand", "2's complement", "overflow"]
- Bad: ["question", "explain", "computer", "system"]

QUESTIONS TO STRUCTURE:

{clean_questions}
"""

    print(f"[*] Stage 2: Structuring with {model}...", end=" ")
    start = time.time()
    response = call_ollama(prompt, model)
    print(f"done ({time.time() - start:.1f}s)")
    return response


# ==============================================================
#  JSON PARSER (with fallbacks)
# ==============================================================
def parse_json_response(response_text):
    """Parse JSON from LLM response with multiple fallback strategies."""

    # Strategy 1: Direct parse
    try:
        data = json.loads(response_text.strip())
        if isinstance(data, list):
            return data
    except json.JSONDecodeError:
        pass

    # Strategy 2: Strip markdown fences
    cleaned = response_text.strip()
    for prefix in ["```json", "```JSON", "```"]:
        if cleaned.startswith(prefix):
            cleaned = cleaned[len(prefix):]
            break
    if cleaned.endswith("```"):
        cleaned = cleaned[:-3]
    cleaned = cleaned.strip()

    try:
        data = json.loads(cleaned)
        if isinstance(data, list):
            return data
    except json.JSONDecodeError:
        pass

    # Strategy 3: Regex extract [ ... ]
    match = re.search(r'\[\s*\{.*\}\s*\]', response_text, re.DOTALL)
    if match:
        try:
            data = json.loads(match.group())
            if isinstance(data, list):
                return data
        except json.JSONDecodeError:
            # Strategy 4: Fix trailing commas
            fixed = re.sub(r',\s*\]', ']', match.group())
            fixed = re.sub(r',\s*\}', '}', fixed)
            try:
                data = json.loads(fixed)
                if isinstance(data, list):
                    return data
            except json.JSONDecodeError:
                pass

    # Failed
    print("[!] Could not parse JSON from LLM response.")
    with open("llm_raw_response.txt", "w", encoding="utf-8") as f:
        f.write(response_text)
    print("    Raw response saved: llm_raw_response.txt")
    return None


# ==============================================================
#  DIAGRAM DETECTION
# ==============================================================
DIAGRAM_KEYWORDS = [
    "draw", "diagram", "flowchart", "flow chart", "block diagram",
    "table", "illustrate", "sketch", "figure", "circuit",
    "architecture", "schematic", "layout", "neat diagram"
]

def detect_diagram(question_text):
    """Check if question requires a diagram."""
    q_lower = question_text.lower()
    return any(kw in q_lower for kw in DIAGRAM_KEYWORDS)


# ==============================================================
#  IMAGE LINKING
# ==============================================================
def build_page_question_map(page_texts, questions):
    """
    Map each question to the page it appears on.
    Returns: dict[question_index -> page_number]
    """
    q_page_map = {}

    for qi, q_entry in enumerate(questions):
        q_text = q_entry.get("question", "")
        # Take first 40 chars as search key (to handle OCR differences)
        search_key = q_text[:40].lower().strip()

        best_page = 0
        best_score = 0

        for page_num, page_text in page_texts.items():
            page_lower = page_text.lower()
            # Check how much of the question start appears on this page
            words = search_key.split()
            matches = sum(1 for w in words if w in page_lower)
            if matches > best_score:
                best_score = matches
                best_page = page_num

        q_page_map[qi] = best_page

    return q_page_map


def link_images(questions, page_texts, image_map):
    """Link extracted images to questions based on page proximity."""
    q_page_map = build_page_question_map(page_texts, questions)

    for qi, q_entry in enumerate(questions):
        page_num = q_page_map.get(qi, 0)
        page_images = image_map.get(page_num, [])

        if page_images:
            q_entry["image_ref"] = page_images
        else:
            q_entry["image_ref"] = []

    return questions


# ==============================================================
#  DEDUPLICATION
# ==============================================================
def deduplicate(questions):
    """Remove duplicate questions based on normalized text."""
    seen = set()
    unique = []
    removed = 0

    for q in questions:
        text = q.get("question", "")
        # Normalize: lowercase, strip, remove extra spaces, take first 80 chars
        normalized = re.sub(r'\s+', ' ', text.lower().strip())[:80]

        # Create hash
        h = hashlib.md5(normalized.encode()).hexdigest()

        if h not in seen:
            seen.add(h)
            unique.append(q)
        else:
            removed += 1
            print(f"    [DEDUP] '{text[:60]}...'")

    if removed:
        print(f"    Removed {removed} duplicate(s)")
    else:
        print("    No duplicates found")

    return unique


# ==============================================================
#  TOPIC AUTO-DETECTION
# ==============================================================
TOPIC_KEYWORDS = {
    "booth": "Computer Arithmetic",
    "restoring": "Computer Arithmetic",
    "non-restoring": "Computer Arithmetic",
    "division algorithm": "Computer Arithmetic",
    "multiply": "Computer Arithmetic",
    "multiplication": "Computer Arithmetic",
    "floating point": "Number Representation",
    "floating-point": "Number Representation",
    "ieee": "Number Representation",
    "ieee 754": "Number Representation",
    "2's complement": "Number Representation",
    "complement": "Number Representation",
    "bcd": "Number Representation",
    "signed": "Number Representation",
    "8086": "8086 Architecture",
    "assembly": "8086 Architecture",
    "segment": "8086 Architecture",
    "physical address": "8086 Architecture",
    "register al": "8086 Architecture",
    "mov": "8086 Architecture",
    "factorial": "8086 Architecture",
    "control signal": "Control Unit",
    "micro-operation": "Control Unit",
    "t-state": "Control Unit",
    "hardwired": "Control Unit",
    "microprogrammed": "Control Unit",
    "execution cycle": "Control Unit",
    "ias": "IAS Computer",
    "von neumann": "Memory Organization",
    "harvard": "Memory Organization",
    "cache": "Memory Organization",
    "mips": "Performance",
    "cpi": "Performance",
    "speedup": "Performance",
    "amdahl": "Performance",
    "clock freq": "Performance",
    "alu": "Processor Organization",
    "datapath": "Processor Organization",
    "processor element": "Processor Organization",
    "functional unit": "Processor Organization",
}


def auto_detect_topic(question):
    """Detect topic from question text using keyword matching."""
    q_lower = question.lower()
    for keyword, topic in TOPIC_KEYWORDS.items():
        if keyword in q_lower:
            return topic
    return "Computer Organization"


# ==============================================================
#  KEYWORD EXTRACTION
# ==============================================================
TECH_TERMS = [
    "booth", "booth's algorithm", "restoring", "non-restoring",
    "division", "multiplication", "multiplicand", "multiplier",
    "quotient", "remainder", "dividend", "divisor",
    "8086", "assembly", "register", "accumulator", "ALU",
    "MAR", "MBR", "PC", "IR", "IBR", "SP", "IP", "AX", "BX", "CX", "DX",
    "CS", "DS", "SS", "ES", "DI", "SI", "AL", "AH", "BL", "BH",
    "IAS", "IAS computer", "Von Neumann", "Harvard",
    "micro-operation", "T-state", "control signal",
    "hardwired", "microprogrammed",
    "IEEE", "IEEE 754", "floating point", "floating-point",
    "2's complement", "1's complement", "sign magnitude", "BCD",
    "MIPS", "CPI", "clock", "pipeline", "speedup",
    "cache", "virtual memory", "segmentation", "physical address",
    "opcode", "operand", "instruction cycle", "fetch", "decode", "execute",
    "flowchart", "flow chart", "algorithm", "binary",
    "overflow", "carry flag", "sign flag", "zero flag",
    "logical address", "memory format", "data representation",
    "block diagram", "functional units", "RLC", "rotate",
]


def extract_keywords(question):
    """Extract strong technical keywords from question text."""
    q_lower = question.lower()
    found = []
    for term in TECH_TERMS:
        if term.lower() in q_lower and term not in found:
            found.append(term)
    return found[:6] if found else ["computer organization"]


# ==============================================================
#  VALIDATION
# ==============================================================
NOISE_INDICATORS = [
    "answer all", "instruction if any", "open book", "closed book",
    "calculator permitted", "page break", "exam type", "apply knowledge"
]


def validate_entries(data):
    """Validate, enrich, and clean entries."""
    valid = []
    removed = 0

    for entry in data:
        if not isinstance(entry, dict):
            removed += 1
            continue

        q = entry.get("question", "").strip()

        # Remove too-short
        if len(q) < 20:
            print(f"    [SKIP] Too short ({len(q)} chars): '{q[:40]}'")
            removed += 1
            continue

        # Remove noise entries
        q_lower = q.lower()
        is_noise = any(kw in q_lower for kw in NOISE_INDICATORS) and len(q) < 80
        if is_noise:
            print(f"    [SKIP] Noise: '{q[:50]}'")
            removed += 1
            continue

        # Ensure valid type
        if entry.get("type") not in ["theory", "numerical", "mixed"]:
            entry["type"] = "theory"

        # Fix/validate topic
        topic = entry.get("topic", "")
        if not topic or topic == "Module N" or len(topic) > 30:
            entry["topic"] = auto_detect_topic(q)

        # Fix/validate keywords
        keywords = entry.get("keywords", [])
        if not keywords or len(keywords) < 2:
            entry["keywords"] = extract_keywords(q)

        # Add diagram detection
        entry["has_diagram"] = detect_diagram(q)

        # Ensure no answer field
        entry.pop("answer", None)
        entry.pop("subtopic", None)
        entry.pop("difficulty", None)
        entry.pop("year", None)
        entry.pop("marks", None)
        entry.pop("exam_type", None)
        entry.pop("module", None)

        # Ensure image_ref exists
        if "image_ref" not in entry:
            entry["image_ref"] = []

        valid.append(entry)

    if removed:
        print(f"    Removed {removed} invalid entries")

    return valid


# ==============================================================
#  SAVE OUTPUT
# ==============================================================
def save_dataset(data, output_path=OUTPUT_FILE):
    with open(output_path, "w", encoding="utf-8") as f:
        f.write('"""\n')
        f.write('Structured dataset - OCR + Ollama pipeline v3 (Multimodal)\n')
        f.write(f'Questions: {len(data)}\n')
        f.write(f'Generated: {time.strftime("%Y-%m-%d %H:%M")}\n')
        f.write('No answers - generated by RAG at query time.\n')
        f.write('"""\n\n')
        f.write("data = ")
        f.write(json.dumps(data, indent=4, ensure_ascii=False))
        f.write("\n")
    print(f"\n[OK] Saved {len(data)} questions to: {output_path}")


# ==============================================================
#  MERGE INTO data.py
# ==============================================================
def merge_into_main(new_data, main_path="data.py"):
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("data_module", main_path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        existing = mod.data
    except Exception:
        print(f"    [!] Could not load {main_path}, creating new")
        existing = []

    existing_q = set(
        re.sub(r'\s+', ' ', q["question"].lower().strip())[:80]
        for q in existing
    )

    added = 0
    for q in new_data:
        norm = re.sub(r'\s+', ' ', q["question"].lower().strip())[:80]
        if norm not in existing_q:
            existing.append(q)
            added += 1

    with open(main_path, "w", encoding="utf-8") as f:
        f.write("data = ")
        f.write(json.dumps(existing, indent=4, ensure_ascii=False))
        f.write("\n")

    print(f"    Merged: {added} new, {len(new_data) - added} skipped")
    print(f"    Total in {main_path}: {len(existing)} questions")


# ==============================================================
#  MAIN PIPELINE
# ==============================================================
def main():
    if len(sys.argv) < 2:
        print("Usage: python pipeline.py <pdf_file> [--model MODEL] [--merge]")
        print()
        print("Examples:")
        print("  python pipeline.py paper.pdf")
        print("  python pipeline.py paper.pdf --model mistral")
        print("  python pipeline.py paper.pdf --merge")
        sys.exit(0)

    pdf_path = sys.argv[1]
    model = DEFAULT_MODEL
    do_merge = "--merge" in sys.argv

    if "--model" in sys.argv:
        idx = sys.argv.index("--model")
        if idx + 1 < len(sys.argv):
            model = sys.argv[idx + 1]

    print("=" * 58)
    print("  PDF -> Dataset Pipeline v3 (Multimodal Production)")
    print(f"  PDF:   {pdf_path}")
    print(f"  Model: {model}")
    print(f"  Merge: {'Yes' if do_merge else 'No'}")
    print("=" * 58)

    # --- 1. OCR + Image Extraction ---
    print("\n>> STEP 1: OCR + Image Extraction")
    page_texts, image_map = extract_from_pdf(pdf_path)

    # --- 2. Pre-clean ---
    print("\n>> STEP 2: Pre-cleaning")
    full_text = "\n\n".join(page_texts[k] for k in sorted(page_texts.keys()))
    cleaned = pre_clean_ocr(full_text)
    print(f"    {len(full_text)} -> {len(cleaned)} chars ({len(full_text)-len(cleaned)} noise removed)")

    with open("debug_precleaned.txt", "w", encoding="utf-8") as f:
        f.write(cleaned)

    # --- 3. Stage 1 LLM: Clean ---
    print("\n>> STEP 3: Stage 1 LLM (Cleaning)")
    clean_questions = stage1_clean(cleaned, model)

    with open("debug_stage1.txt", "w", encoding="utf-8") as f:
        f.write(clean_questions)
    print(f"    Output: {len(clean_questions)} chars")

    # --- 4. Stage 2 LLM: Structure ---
    print("\n>> STEP 4: Stage 2 LLM (Structuring)")
    structured = stage2_structure(clean_questions, model)

    with open("debug_stage2.txt", "w", encoding="utf-8") as f:
        f.write(structured)

    # --- 5. Parse JSON ---
    print("\n>> STEP 5: Parsing JSON")
    parsed = parse_json_response(structured)
    if parsed is None:
        print("[X] Failed. Check debug_stage2.txt and llm_raw_response.txt")
        sys.exit(1)
    print(f"    Parsed {len(parsed)} entries")

    # --- 6. Validate ---
    print("\n>> STEP 6: Validation")
    validated = validate_entries(parsed)
    print(f"    Valid entries: {len(validated)}")

    # --- 7. Deduplicate ---
    print("\n>> STEP 7: Deduplication")
    deduped = deduplicate(validated)
    print(f"    Unique entries: {len(deduped)}")

    # --- 8. Link images ---
    print("\n>> STEP 8: Image Linking")
    linked = link_images(deduped, page_texts, image_map)
    img_linked = sum(1 for q in linked if q.get("image_ref"))
    diagram_count = sum(1 for q in linked if q.get("has_diagram"))
    print(f"    Questions with images: {img_linked}")
    print(f"    Questions with diagrams: {diagram_count}")

    # --- 9. Summary ---
    print("\n" + "-" * 58)
    print(f"  FINAL DATASET: {len(linked)} questions")
    print("-" * 58)
    for i, q in enumerate(linked):
        diag = " [DIAGRAM]" if q.get("has_diagram") else ""
        imgs = f" [{len(q.get('image_ref',[]))} img]" if q.get("image_ref") else ""
        print(f"  Q{i+1}: [{q['type']:10}] [{q['topic']:25}]{diag}{imgs}")
        print(f"       {q['question'][:75]}...")
    print("-" * 58)

    # --- 10. Save ---
    print("\n>> STEP 9: Saving")
    save_dataset(linked)

    # --- 11. Merge ---
    if do_merge:
        print("\n>> STEP 10: Merging into data.py")
        merge_into_main(linked)

    print("\n" + "=" * 58)
    print(f"  [OK] Pipeline v3 complete!")
    print(f"  Questions: {len(linked)}")
    print(f"  Diagrams:  {diagram_count}")
    print(f"  Images:    {img_linked}")
    print(f"  Output:    {OUTPUT_FILE}")
    print("=" * 58)


if __name__ == "__main__":
    main()
