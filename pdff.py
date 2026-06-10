from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import Flowable

# ── Colors ──────────────────────────────────────────────────────────────
DARK_BLUE   = HexColor("#1a237e")
MID_BLUE    = HexColor("#283593")
ACCENT_BLUE = HexColor("#1565c0")
LIGHT_BLUE  = HexColor("#e3f2fd")
TEAL        = HexColor("#006064")
LIGHT_TEAL  = HexColor("#e0f7fa")
ORANGE      = HexColor("#e65100")
LIGHT_ORANGE= HexColor("#fff3e0")
GREEN       = HexColor("#1b5e20")
LIGHT_GREEN = HexColor("#e8f5e9")
GREY_BG     = HexColor("#f5f5f5")
BORDER_GREY = HexColor("#b0bec5")
CODE_BG     = HexColor("#263238")
CODE_FG     = HexColor("#cfd8dc")
YELLOW_HL   = HexColor("#fff9c4")

# ── Document ─────────────────────────────────────────────────────────────
doc = SimpleDocTemplate(
    "/mnt/user-data/outputs/8086_Microprocessor_Complete_Guide.pdf",
    pagesize=A4,
    leftMargin=1.8*cm, rightMargin=1.8*cm,
    topMargin=2*cm, bottomMargin=2*cm,
    title="8086 Microprocessor – Complete Study Guide",
    author="Study Notes"
)

W = A4[0] - 3.6*cm   # usable width

styles = getSampleStyleSheet()

# ── Custom styles ─────────────────────────────────────────────────────────
def S(name, **kw):
    return ParagraphStyle(name, **kw)

sTitle = S("sTitle", fontSize=28, textColor=white, alignment=TA_CENTER,
           spaceAfter=4, fontName="Helvetica-Bold", leading=34)
sSubtitle = S("sSubtitle", fontSize=13, textColor=HexColor("#bbdefb"),
              alignment=TA_CENTER, spaceAfter=6, fontName="Helvetica")

sChapter = S("sChapter", fontSize=18, textColor=white, fontName="Helvetica-Bold",
             spaceBefore=4, spaceAfter=4, leading=22)
sSection = S("sSection", fontSize=13, textColor=DARK_BLUE, fontName="Helvetica-Bold",
             spaceBefore=10, spaceAfter=4, leading=16)
sSubsec  = S("sSubsec",  fontSize=11, textColor=ACCENT_BLUE, fontName="Helvetica-Bold",
             spaceBefore=8, spaceAfter=3, leading=14)
sBody    = S("sBody", fontSize=10, textColor=HexColor("#212121"), fontName="Helvetica",
             leading=15, spaceAfter=5, alignment=TA_JUSTIFY)
sBullet  = S("sBullet", fontSize=10, textColor=HexColor("#212121"), fontName="Helvetica",
             leading=14, spaceAfter=3, leftIndent=14, firstLineIndent=-10)
sCode    = S("sCode", fontSize=9, textColor=CODE_FG, fontName="Courier",
             leading=12, spaceAfter=2, backColor=CODE_BG,
             leftIndent=8, rightIndent=8, spaceBefore=2)
sNote    = S("sNote", fontSize=9.5, textColor=TEAL, fontName="Helvetica-Oblique",
             leading=13, spaceAfter=4, leftIndent=10)
sCaption = S("sCaption", fontSize=9, textColor=HexColor("#546e7a"), fontName="Helvetica-Oblique",
             alignment=TA_CENTER, spaceAfter=6)
sTH      = S("sTH", fontSize=9.5, textColor=white, fontName="Helvetica-Bold",
             alignment=TA_CENTER, leading=12)
sTD      = S("sTD", fontSize=9, textColor=HexColor("#212121"), fontName="Helvetica",
             leading=12, alignment=TA_LEFT)
sTDc     = S("sTDc", fontSize=9, textColor=HexColor("#212121"), fontName="Helvetica",
             leading=12, alignment=TA_CENTER)
sImportant = S("sImportant", fontSize=10, textColor=ORANGE, fontName="Helvetica-Bold",
               leading=14, spaceAfter=4, leftIndent=10)
sKeypoint  = S("sKeypoint", fontSize=10, textColor=GREEN, fontName="Helvetica-Bold",
               leading=14, spaceAfter=4, leftIndent=10)

# ── Helpers ───────────────────────────────────────────────────────────────
def chapter_header(title, subtitle=""):
    items = []
    data = [[Paragraph(title, sChapter)]]
    if subtitle:
        data.append([Paragraph(subtitle, S("chs", fontSize=10, textColor=HexColor("#90caf9"),
                                            fontName="Helvetica", leading=13))])
    t = Table(data, colWidths=[W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), DARK_BLUE),
        ("TOPPADDING",   (0,0), (-1,-1), 10),
        ("BOTTOMPADDING",(0,0), (-1,-1), 10),
        ("LEFTPADDING",  (0,0), (-1,-1), 14),
        ("RIGHTPADDING", (0,0), (-1,-1), 14),
        ("ROWBACKGROUNDS",(0,0),(-1,-1),[DARK_BLUE]),
    ]))
    items.append(t)
    items.append(Spacer(1, 8))
    return items

def section(title):
    return [Paragraph(title, sSection), HRFlowable(width=W, thickness=1.5,
            color=ACCENT_BLUE, spaceAfter=4)]

def subsection(title):
    return [Paragraph(title, sSubsec)]

def body(text):
    return [Paragraph(text, sBody)]

def bullet(text):
    return [Paragraph("• " + text, sBullet)]

def bullets(items):
    return [Paragraph("• " + i, sBullet) for i in items]

def code_block(lines):
    result = []
    for ln in lines:
        result.append(Paragraph(ln.replace(" ", "&nbsp;").replace("<","&lt;").replace(">","&gt;"), sCode))
    return result

def note(text):
    data = [[Paragraph("📌 " + text, sNote)]]
    t = Table(data, colWidths=[W])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),LIGHT_TEAL),
        ("BOX",(0,0),(-1,-1),1,TEAL),
        ("TOPPADDING",(0,0),(-1,-1),6),
        ("BOTTOMPADDING",(0,0),(-1,-1),6),
        ("LEFTPADDING",(0,0),(-1,-1),10),
    ]))
    return [Spacer(1,3), t, Spacer(1,5)]

def important(text):
    data = [[Paragraph("⚠️  " + text, sImportant)]]
    t = Table(data, colWidths=[W])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),LIGHT_ORANGE),
        ("BOX",(0,0),(-1,-1),1,ORANGE),
        ("TOPPADDING",(0,0),(-1,-1),6),
        ("BOTTOMPADDING",(0,0),(-1,-1),6),
        ("LEFTPADDING",(0,0),(-1,-1),10),
    ]))
    return [Spacer(1,3), t, Spacer(1,5)]

def keypoint(text):
    data = [[Paragraph("✅  " + text, sKeypoint)]]
    t = Table(data, colWidths=[W])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),LIGHT_GREEN),
        ("BOX",(0,0),(-1,-1),1,GREEN),
        ("TOPPADDING",(0,0),(-1,-1),6),
        ("BOTTOMPADDING",(0,0),(-1,-1),6),
        ("LEFTPADDING",(0,0),(-1,-1),10),
    ]))
    return [Spacer(1,3), t, Spacer(1,5)]

def make_table(headers, rows, col_widths=None):
    if col_widths is None:
        col_widths = [W/len(headers)] * len(headers)
    data = [[Paragraph(h, sTH) for h in headers]]
    for row in rows:
        data.append([Paragraph(str(c), sTD) if i == 0 else Paragraph(str(c), sTDc)
                     for i, c in enumerate(row)])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND",   (0,0), (-1,0), DARK_BLUE),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[white, GREY_BG]),
        ("GRID",         (0,0), (-1,-1), 0.5, BORDER_GREY),
        ("TOPPADDING",   (0,0), (-1,-1), 5),
        ("BOTTOMPADDING",(0,0), (-1,-1), 5),
        ("LEFTPADDING",  (0,0), (-1,-1), 6),
        ("RIGHTPADDING", (0,0), (-1,-1), 6),
        ("VALIGN",       (0,0), (-1,-1), "MIDDLE"),
    ]))
    return [Spacer(1,4), t, Spacer(1,6)]

def two_col(left_items, right_items, lw=None, rw=None):
    lw = lw or W*0.5
    rw = rw or W*0.5 - 4
    t = Table([[left_items, right_items]], colWidths=[lw, rw])
    t.setStyle(TableStyle([
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("LEFTPADDING",(0,0),(-1,-1),0),
        ("RIGHTPADDING",(0,0),(-1,-1),4),
    ]))
    return [t]

def sp(n=6):
    return [Spacer(1, n)]

# ════════════════════════════════════════════════════════════════════════
# BUILD CONTENT
# ════════════════════════════════════════════════════════════════════════
story = []

# ──────────────────────────────────────────────────────────────────────
# COVER PAGE
# ──────────────────────────────────────────────────────────────────────
story += [Spacer(1, 3*cm)]
cover_data = [
    [Paragraph("8086 MICROPROCESSOR", sTitle)],
    [Paragraph("Complete Study Guide", sSubtitle)],
    [Spacer(1, 8)],
    [Paragraph("Architecture · Registers · Memory · Addressing Modes · Instruction Set · Assembly Programming",
               S("cov2", fontSize=10, textColor=HexColor("#90caf9"), alignment=TA_CENTER,
                 fontName="Helvetica-Oblique"))],
]
ct = Table(cover_data, colWidths=[W])
ct.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,-1), DARK_BLUE),
    ("TOPPADDING",(0,0),(-1,-1),18),
    ("BOTTOMPADDING",(0,0),(-1,-1),18),
    ("LEFTPADDING",(0,0),(-1,-1),20),
    ("RIGHTPADDING",(0,0),(-1,-1),20),
]))
story.append(ct)
story += [Spacer(1, 1.5*cm)]

# TOC preview
toc_items = [
    "1. Introduction to 8086 Microprocessor",
    "2. 8086 Architecture – BIU & EU",
    "3. Registers of 8086",
    "4. Flag Register in Detail",
    "5. Memory Segmentation & Physical Address Calculation",
    "6. Addressing Modes",
    "7. Instruction Set Overview",
    "8. Data Transfer Instructions",
    "9. Arithmetic Instructions",
    "10. Logical Instructions",
    "11. String Manipulation Instructions",
    "12. Processor Control Instructions",
    "13. Control Transfer Instructions",
    "14. Assembly Language Programming Examples",
    "15. Common Exam Questions & Key Formulas",
]
toc_data = [[Paragraph("📋  Table of Contents", S("toch", fontSize=13, textColor=DARK_BLUE,
             fontName="Helvetica-Bold"))]]
for item in toc_items:
    toc_data.append([Paragraph(item, S("toci", fontSize=10, textColor=HexColor("#37474f"),
                                        fontName="Helvetica", leading=16))])
toc_t = Table(toc_data, colWidths=[W])
toc_t.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),LIGHT_BLUE),
    ("BACKGROUND",(0,1),(-1,-1),GREY_BG),
    ("BOX",(0,0),(-1,-1),1,BORDER_GREY),
    ("TOPPADDING",(0,0),(-1,-1),5),
    ("BOTTOMPADDING",(0,0),(-1,-1),5),
    ("LEFTPADDING",(0,0),(-1,-1),12),
]))
story.append(toc_t)
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 1 – INTRODUCTION
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 1", "Introduction to the 8086 Microprocessor")

story += section("What is the 8086 Microprocessor?")
story += body(
    "The <b>Intel 8086</b> is a 16-bit microprocessor introduced by Intel in <b>1978</b>. "
    "It was the first member of the x86 family — the architecture that still powers modern PCs. "
    "It processes 16-bit data in one operation, has a 20-bit address bus (giving 1 MB memory access), "
    "and introduced segmented memory, a concept still relevant today."
)
story += keypoint("The 8086 is a 16-bit processor with a 20-bit address bus, capable of addressing up to 1 MB (2²⁰ = 1,048,576 bytes) of memory.")

story += section("Key Features at a Glance")
story += make_table(
    ["Feature", "Detail"],
    [
        ["Data Bus Width", "16 bits (processes 16-bit data at once)"],
        ["Address Bus Width", "20 bits (addresses 00000H to FFFFFH = 1 MB)"],
        ["Number of Registers", "14 registers, all 16-bit"],
        ["Instruction Prefetch Queue", "6-byte FIFO queue for pipelining"],
        ["Clock Speed (original)", "5 MHz – 10 MHz"],
        ["Transistors", "~29,000"],
        ["Architecture Type", "CISC (Complex Instruction Set Computer)"],
        ["Operating Modes", "Minimum mode and Maximum mode"],
    ],
    col_widths=[W*0.38, W*0.62]
)
story += note(
    "The 6-byte instruction prefetch queue allows the BIU to fetch the next instruction "
    "while the EU is executing the current one — this is an early form of pipelining."
)
story += sp()

story += section("Why is the 8086 Important?")
story += bullets([
    "It established the x86 instruction set architecture (ISA) used in virtually all modern desktop and laptop CPUs.",
    "It introduced segmented memory, allowing a 16-bit processor to address more than 64 KB (up to 1 MB).",
    "It is a foundational topic in Computer Organization and Architecture (COA) courses worldwide.",
    "Understanding the 8086 provides a solid base for learning modern 32-bit (80386) and 64-bit processors.",
])
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 2 – ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 2", "8086 Architecture – BIU and EU")

story += section("Overall Architecture")
story += body(
    "The 8086 CPU is internally divided into two independent functional units that work in parallel: "
    "the <b>Bus Interface Unit (BIU)</b> and the <b>Execution Unit (EU)</b>. "
    "This division is the key to the 8086's performance — while the EU executes one instruction, "
    "the BIU is already fetching the next one."
)

story += section("Bus Interface Unit (BIU)")
story += body(
    "The BIU is the communication layer between the CPU and the outside world (memory and I/O devices). "
    "It handles ALL bus operations."
)
story += subsection("Functions of the BIU:")
story += bullets([
    "<b>Instruction Fetching:</b> Fetches instructions from memory and places them in the 6-byte instruction queue.",
    "<b>Address Generation:</b> Contains a 20-bit adder that computes physical addresses from segment:offset pairs.",
    "<b>Data Transfer:</b> Manages reading data from memory and writing results back to memory.",
    "<b>I/O Operations:</b> Handles communication with I/O ports.",
])
story += subsection("Components of the BIU:")
story += bullets([
    "<b>4 Segment Registers:</b> CS, DS, SS, ES — hold the base addresses of memory segments.",
    "<b>Instruction Pointer (IP):</b> Holds the offset of the next instruction within the code segment.",
    "<b>6-Byte Instruction Queue (Prefetch Buffer):</b> A FIFO buffer that stores up to 6 pre-fetched instruction bytes.",
    "<b>Address Adder (20-bit):</b> Computes physical address = Segment × 10H + Offset.",
    "<b>Internal Communication Buses:</b> C-BUS and B-BUS for internal data movement.",
])
story += note(
    "The BIU refills the instruction queue whenever it has 2 or more empty bytes and the EU is not "
    "requesting a memory access. This keeps the pipeline filled."
)

story += section("Execution Unit (EU)")
story += body(
    "The EU is responsible for actually executing instructions. It receives instruction bytes from the "
    "BIU's queue, decodes them, and carries out the required operations."
)
story += subsection("Functions of the EU:")
story += bullets([
    "<b>Instruction Decoding:</b> Interprets each instruction's opcode and determines what operation to perform.",
    "<b>Instruction Execution:</b> Performs arithmetic, logical, data transfer, and control operations.",
    "<b>Flag Management:</b> Updates the 16-bit flag register after operations.",
    "<b>Address Calculation:</b> Calculates effective addresses for memory operands and passes them to the BIU.",
])
story += subsection("Components of the EU:")
story += bullets([
    "<b>ALU (Arithmetic Logic Unit):</b> Performs all arithmetic (add, sub, mul, div) and logical (AND, OR, XOR, NOT) operations.",
    "<b>General Purpose Registers:</b> AX, BX, CX, DX — used for data storage and manipulation.",
    "<b>Pointer & Index Registers:</b> SP, BP, SI, DI — used for addressing.",
    "<b>Flag Register (16-bit):</b> Reflects the result of operations.",
    "<b>Operands Latch:</b> Temporary storage for operands during execution.",
])

story += section("How BIU and EU Work Together (Pipelining)")
story += body(
    "The BIU and EU operate concurrently, creating a simple 2-stage pipeline:"
)

pipeline_data = [
    [Paragraph("Clock Cycle", sTH), Paragraph("BIU Activity", sTH), Paragraph("EU Activity", sTH)],
    [Paragraph("T1", sTDc), Paragraph("Fetches Instruction 1 → Queue", sTD), Paragraph("(idle — queue empty)", sTD)],
    [Paragraph("T2", sTDc), Paragraph("Fetches Instruction 2 → Queue", sTD), Paragraph("Executes Instruction 1", sTD)],
    [Paragraph("T3", sTDc), Paragraph("Fetches Instruction 3 → Queue", sTD), Paragraph("Executes Instruction 2", sTD)],
    [Paragraph("T4", sTDc), Paragraph("Fetches Instruction 4 → Queue", sTD), Paragraph("Executes Instruction 3", sTD)],
]
pt = Table(pipeline_data, colWidths=[W*0.18, W*0.42, W*0.40])
pt.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),DARK_BLUE),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[white, GREY_BG]),
    ("GRID",(0,0),(-1,-1),0.5,BORDER_GREY),
    ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),
    ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
]))
story += [Spacer(1,4), pt, Spacer(1,6)]
story += keypoint(
    "BIU and EU work simultaneously. The BIU fetches the NEXT instruction while the EU executes the CURRENT one."
)
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 3 – REGISTERS
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 3", "Registers of the 8086 Microprocessor")

story += body(
    "The 8086 has <b>14 registers</b>, each 16 bits wide. They are organized into four groups: "
    "General Purpose Registers, Segment Registers, Pointer and Index Registers, and the Flag Register."
)

story += section("1. General Purpose Registers (4 registers)")
story += body(
    "These registers hold data, operands, and results. Each 16-bit register can be split into "
    "two independent 8-bit registers (High and Low byte)."
)
story += make_table(
    ["Register", "Full Name", "High Byte", "Low Byte", "Primary / Special Use"],
    [
        ["AX", "Accumulator", "AH", "AL", "Default for arithmetic, I/O, MUL/DIV results"],
        ["BX", "Base Register", "BH", "BL", "Memory addressing (offset in indirect modes)"],
        ["CX", "Count Register", "CH", "CL", "Loop counter (LOOP, REP), shift count (CL)"],
        ["DX", "Data Register", "DH", "DL", "I/O port address, extended MUL/DIV (DX:AX)"],
    ],
    col_widths=[W*0.10, W*0.18, W*0.10, W*0.10, W*0.52]
)
story += subsection("Detailed Notes on Each Register:")
story += bullets([
    "<b>AX (Accumulator):</b> Implicitly used by MUL and DIV instructions. For 8-bit MUL: result in AX = AL × operand. For 16-bit MUL: result in DX:AX = AX × operand. For I/O, IN/OUT default to AL/AX.",
    "<b>BX (Base Register):</b> Only general-purpose register that can be used as a memory pointer (inside square brackets). Example: MOV AX, [BX] reads from the address held in BX.",
    "<b>CX (Count Register):</b> Automatically decremented by LOOP instructions. Used by REP prefix with string instructions.",
    "<b>DX (Data Register):</b> Holds the upper 16 bits of a 32-bit product (DX:AX) after 16-bit MUL. Also holds port address for indirect I/O (IN AL, DX).",
])

story += section("2. Segment Registers (4 registers)")
story += body(
    "Segment registers define the starting addresses of four memory segments. "
    "They are part of the BIU and enable 8086 to address 1 MB using only 16-bit registers."
)
story += make_table(
    ["Register", "Full Name", "Paired Offset Register(s)", "Memory Segment Purpose"],
    [
        ["CS", "Code Segment", "IP (Instruction Pointer)", "Holds executable instructions (code)"],
        ["DS", "Data Segment", "BX, SI, DI, direct addresses", "Holds program data variables"],
        ["SS", "Stack Segment", "SP (Stack Pointer), BP (Base Pointer)", "Stack memory for PUSH/POP/CALL/RET"],
        ["ES", "Extra Segment", "DI (in string operations)", "Extra data segment, used by string instructions"],
    ],
    col_widths=[W*0.09, W*0.18, W*0.29, W*0.44]
)
story += important(
    "Segment registers CANNOT be directly loaded with an immediate value. "
    "You must first load the value into a general-purpose register and then MOV it to the segment register. "
    "Example: MOV AX, 2000H  /  MOV DS, AX"
)

story += section("3. Pointer and Index Registers (4 registers)")
story += make_table(
    ["Register", "Full Name", "Default Segment", "Primary Use"],
    [
        ["SP", "Stack Pointer", "SS (Stack Segment)", "Points to the top of the stack. Auto-decremented by PUSH, incremented by POP."],
        ["BP", "Base Pointer", "SS (Stack Segment)", "Used to access parameters and local variables on the stack frame."],
        ["SI", "Source Index", "DS (Data Segment)", "Source address in string operations (MOVS, LODS, CMPS)."],
        ["DI", "Destination Index", "ES (Extra Segment)", "Destination address in string operations (MOVS, STOS, SCAS)."],
    ],
    col_widths=[W*0.09, W*0.17, W*0.19, W*0.55]
)
story += note(
    "SP and BP default to the Stack Segment (SS). SI and DI default to DS and ES respectively, "
    "but a segment override prefix can change this."
)

story += section("4. Instruction Pointer (IP)")
story += body(
    "IP is a special-purpose register in the BIU that holds the <b>offset address</b> of the "
    "next instruction to be fetched from the Code Segment. "
    "It is automatically incremented after each instruction fetch. "
    "<b>IP cannot be directly accessed by the programmer</b> — it is modified only by jump, "
    "call, and return instructions."
)
story += keypoint("Physical address of next instruction = CS × 10H + IP")
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 4 – FLAG REGISTER
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 4", "The Flag Register – Detailed Explanation")

story += body(
    "The 8086 flag register is a <b>16-bit register</b> also called the <b>Program Status Word (PSW)</b>. "
    "Only <b>9 bits</b> are used — 6 status (condition) flags and 3 control flags. "
    "The remaining 7 bits are unused."
)

# Flag layout visual
flag_layout = [
    [Paragraph("Bit 15", sTH), Paragraph("14", sTH), Paragraph("13", sTH),
     Paragraph("12", sTH), Paragraph("11<br/><b>OF</b>", sTH),
     Paragraph("10<br/><b>DF</b>", sTH), Paragraph("9<br/><b>IF</b>", sTH),
     Paragraph("8<br/><b>TF</b>", sTH), Paragraph("7<br/><b>SF</b>", sTH),
     Paragraph("6<br/><b>ZF</b>", sTH), Paragraph("5", sTH),
     Paragraph("4<br/><b>AF</b>", sTH), Paragraph("3", sTH),
     Paragraph("2<br/><b>PF</b>", sTH), Paragraph("1", sTH),
     Paragraph("0<br/><b>CF</b>", sTH)],
    [Paragraph("×", sTDc)] * 4 +
    [Paragraph("OF", S("flg", fontSize=8, fontName="Helvetica-Bold", textColor=ORANGE, alignment=TA_CENTER))] +
    [Paragraph("DF", S("flg2", fontSize=8, fontName="Helvetica-Bold", textColor=ACCENT_BLUE, alignment=TA_CENTER))] +
    [Paragraph("IF", S("flg2", fontSize=8, fontName="Helvetica-Bold", textColor=ACCENT_BLUE, alignment=TA_CENTER))] +
    [Paragraph("TF", S("flg2", fontSize=8, fontName="Helvetica-Bold", textColor=ACCENT_BLUE, alignment=TA_CENTER))] +
    [Paragraph("SF", S("flg", fontSize=8, fontName="Helvetica-Bold", textColor=GREEN, alignment=TA_CENTER))] +
    [Paragraph("ZF", S("flg", fontSize=8, fontName="Helvetica-Bold", textColor=GREEN, alignment=TA_CENTER))] +
    [Paragraph("×", sTDc)] +
    [Paragraph("AF", S("flg", fontSize=8, fontName="Helvetica-Bold", textColor=GREEN, alignment=TA_CENTER))] +
    [Paragraph("×", sTDc)] +
    [Paragraph("PF", S("flg", fontSize=8, fontName="Helvetica-Bold", textColor=GREEN, alignment=TA_CENTER))] +
    [Paragraph("×", sTDc)] +
    [Paragraph("CF", S("flg", fontSize=8, fontName="Helvetica-Bold", textColor=GREEN, alignment=TA_CENTER))],
]
fl = Table(flag_layout, colWidths=[W/16]*16)
fl.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),DARK_BLUE),
    ("BACKGROUND",(4,1),(4,1),LIGHT_ORANGE),
    ("BACKGROUND",(5,1),(7,1),LIGHT_BLUE),
    ("BACKGROUND",(8,1),(8,1),LIGHT_GREEN),
    ("BACKGROUND",(9,1),(9,1),LIGHT_GREEN),
    ("BACKGROUND",(11,1),(11,1),LIGHT_GREEN),
    ("BACKGROUND",(13,1),(13,1),LIGHT_GREEN),
    ("BACKGROUND",(15,1),(15,1),LIGHT_GREEN),
    ("BOX",(0,0),(-1,-1),1,BORDER_GREY),
    ("GRID",(0,0),(-1,-1),0.5,BORDER_GREY),
    ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4),
    ("ALIGN",(0,0),(-1,-1),"CENTER"),
]))
story += [Spacer(1,4), fl, Spacer(1,4)]

legend = [
    [Paragraph("🟠 OF = Control/Overflow", S("leg", fontSize=9, textColor=ORANGE, fontName="Helvetica"))],
    [Paragraph("🔵 DF, IF, TF = Control Flags", S("leg", fontSize=9, textColor=ACCENT_BLUE, fontName="Helvetica"))],
    [Paragraph("🟢 CF, PF, AF, ZF, SF = Status Flags", S("leg", fontSize=9, textColor=GREEN, fontName="Helvetica"))],
]
lt = Table(legend, colWidths=[W])
lt.setStyle(TableStyle([
    ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2),
    ("LEFTPADDING",(0,0),(-1,-1),6),
]))
story.append(lt)
story += sp(8)

story += section("Status (Condition) Flags — Set by arithmetic/logical results")
story += make_table(
    ["Flag", "Name", "Set (=1) When...", "Cleared (=0) When..."],
    [
        ["CF", "Carry Flag", "Carry/borrow out of MSB (bit 7 for byte, bit 15 for word)", "No carry/borrow occurs"],
        ["PF", "Parity Flag", "Low byte of result has even number of 1-bits", "Low byte has odd number of 1-bits"],
        ["AF", "Auxiliary Carry", "Carry from bit 3 to bit 4 (used in BCD/DAA/DAS)", "No carry from nibble"],
        ["ZF", "Zero Flag", "Result of operation is zero", "Result is non-zero"],
        ["SF", "Sign Flag", "MSB of result = 1 (result is negative in signed arithmetic)", "MSB = 0 (positive result)"],
        ["OF", "Overflow Flag", "Signed result too large for destination size (C7 XOR C6)", "No signed overflow"],
    ],
    col_widths=[W*0.07, W*0.18, W*0.45, W*0.30]
)

story += section("Control Flags — Set by programmer to control CPU behavior")
story += make_table(
    ["Flag", "Name", "=1 Effect", "=0 Effect", "Instructions to Set/Clear"],
    [
        ["DF", "Direction Flag", "String ops auto-DECREMENT SI/DI (process backward)", "String ops auto-INCREMENT SI/DI", "STD (set), CLD (clear)"],
        ["IF", "Interrupt Enable", "INTR pin interrupts are ENABLED (maskable interrupts work)", "INTR interrupts DISABLED", "STI (set), CLI (clear)"],
        ["TF", "Trap Flag", "Single-step mode: interrupt after EVERY instruction (used by debuggers)", "Normal execution mode", "Set/clear via PUSHF/POPF"],
    ],
    col_widths=[W*0.07, W*0.16, W*0.28, W*0.28, W*0.21]
)

story += section("Flag Examples – CMP Instruction")
story += body(
    "The CMP instruction subtracts the source from the destination WITHOUT storing the result, "
    "but it DOES set the flags. Given CMP A, B (computes A - B):"
)
story += make_table(
    ["Condition", "CF", "ZF", "SF", "Meaning"],
    [
        ["A > B (unsigned)", "0", "0", "0", "Positive non-zero result, no borrow"],
        ["A = B", "0", "1", "0", "Result is exactly zero"],
        ["A < B (unsigned)", "1", "0", "1", "Borrow occurred, result is negative"],
    ],
    col_widths=[W*0.28, W*0.10, W*0.10, W*0.10, W*0.42]
)
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 5 – MEMORY SEGMENTATION
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 5", "Memory Segmentation & Physical Address Calculation")

story += section("Why Segmentation?")
story += body(
    "The 8086 has a <b>16-bit data path</b> but needs to address <b>1 MB of memory</b> "
    "(which requires 20 bits). "
    "Segmentation solves this by splitting memory into segments, each up to 64 KB. "
    "A 20-bit physical address is formed from a 16-bit segment register and a 16-bit offset."
)
story += note(
    "Memory space: 00000H to FFFFFH  →  1 MB total  =  16 overlapping 64 KB segments "
    "(since 1 MB ÷ 64 KB = 16)."
)

story += section("The Four Segments")
story += make_table(
    ["Segment", "Register", "Holds", "Physical Address Formula"],
    [
        ["Code Segment", "CS", "Executable program instructions", "CS × 10H + IP"],
        ["Data Segment", "DS", "Variables, constants, program data", "DS × 10H + Effective Offset"],
        ["Stack Segment", "SS", "Stack (LIFO) — PUSH/POP/CALL/RET", "SS × 10H + SP (or BP)"],
        ["Extra Segment", "ES", "Additional data (esp. string destinations)", "ES × 10H + DI"],
    ],
    col_widths=[W*0.18, W*0.12, W*0.35, W*0.35]
)

story += section("Physical Address Calculation — The Formula")
story += body(
    "The 8086 BIU contains a 20-bit adder that computes the physical address as:"
)

formula_data = [[
    Paragraph(
        "<b>Physical Address = Segment Register × 10H + Offset Register</b>",
        S("form", fontSize=13, textColor=white, fontName="Helvetica-Bold",
          alignment=TA_CENTER, leading=18)
    )
]]
ft = Table(formula_data, colWidths=[W])
ft.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,-1),ACCENT_BLUE),
    ("TOPPADDING",(0,0),(-1,-1),12),("BOTTOMPADDING",(0,0),(-1,-1),12),
    ("LEFTPADDING",(0,0),(-1,-1),16),
]))
story += [Spacer(1,4), ft, Spacer(1,8)]

story += body(
    "Multiplying by 10H (hexadecimal 16) is equivalent to shifting the segment register value "
    "left by 4 bits. This gives a 20-bit base address, to which the 16-bit offset is added."
)

story += section("Step-by-Step Examples")
story += subsection("Example 1: CS = 1111H, IP = 1232H")
story += body("Physical Address of next instruction:")
story += code_block([
    "CS   = 1111H",
    "IP   = 1232H",
    "",
    "Step 1: CS × 10H = 1111H × 10H = 11110H  (shift left 1 hex digit = append 0)",
    "Step 2: Add IP:   11110H",
    "                + 01232H",
    "                ─────────",
    "         PA   =  12342H",
])
story += body("So the next instruction is fetched from physical memory address <b>12342H</b>.")
story += sp(6)

story += subsection("Example 2: DS = 3333H, BX = 0020H  (for MOV AX, [BX])")
story += code_block([
    "DS   = 3333H",
    "BX   = 0020H  (Offset)",
    "",
    "PA = 3333H × 10H + 0020H",
    "   = 33330H + 0020H",
    "   = 33350H",
])
story += sp(6)

story += subsection("Example 3: CS = 4232H, IP = 1292H  (from 2025 exam)")
story += code_block([
    "PA = CS × 10H + IP",
    "   = 4232H × 10H + 1292H",
    "   = 42320H + 1292H",
    "   = 435B2H",
])
story += sp(6)

story += subsection("Example 4: CS = 4042H, IP = 0580H  (from 2023 exam)")
story += code_block([
    "PA = 4042H × 10H + 0580H",
    "   = 40420H + 0580H",
    "   = 409A0H",
])
story += sp(6)

story += section("Segment Overlapping")
story += body(
    "Two different segment:offset pairs can point to the SAME physical address. "
    "For example, CS:0010H and CS+1:0000H both give physical address "
    "(CS × 10H + 0010H) = ((CS+1) × 10H + 0000H). "
    "This is possible because segments start every 16 bytes (paragraph boundary), "
    "so adjacent segments overlap by 64 KB - 16 B."
)

story += section("Memory Segment Map")
story += body(
    "At any time, the 8086 is working with four active 64 KB segments. "
    "These segments may overlap or be contiguous. Example layout:"
)
seg_data = [
    [Paragraph("Segment", sTH), Paragraph("Register Value (Example)", sTH),
     Paragraph("Physical Start", sTH), Paragraph("Physical End", sTH)],
    [Paragraph("Data", sTD), Paragraph("DS = 2000H", sTDc), Paragraph("20000H", sTDc), Paragraph("2FFFFH", sTDc)],
    [Paragraph("Code", sTD), Paragraph("CS = 3000H", sTDc), Paragraph("30000H", sTDc), Paragraph("3FFFFH", sTDc)],
    [Paragraph("Stack", sTD), Paragraph("SS = 5000H", sTDc), Paragraph("50000H", sTDc), Paragraph("5FFFFH", sTDc)],
    [Paragraph("Extra", sTD), Paragraph("ES = 7000H", sTDc), Paragraph("70000H", sTDc), Paragraph("7FFFFH", sTDc)],
]
st2 = Table(seg_data, colWidths=[W*0.20, W*0.28, W*0.26, W*0.26])
st2.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),DARK_BLUE),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[white,GREY_BG]),
    ("GRID",(0,0),(-1,-1),0.5,BORDER_GREY),
    ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),
    ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
]))
story += [Spacer(1,4), st2, Spacer(1,6)]
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 6 – ADDRESSING MODES
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 6", "Addressing Modes of the 8086")

story += body(
    "An <b>addressing mode</b> defines HOW the CPU locates the operand for an instruction. "
    "The 8086 supports a rich set of addressing modes that make it flexible and powerful. "
    "Understanding addressing modes is crucial for writing efficient assembly language programs "
    "and is a very common exam topic."
)

story += section("1. Immediate Addressing Mode")
story += body(
    "The operand (data) is <b>part of the instruction itself</b>. "
    "The CPU does not need to access memory to get the data — it's embedded in the instruction bytes."
)
story += bullets([
    "Used to load constants directly into registers or memory.",
    "The immediate value is encoded in the instruction stream.",
    "Cannot use immediate mode as the destination (you can't store TO an immediate value).",
])
story += code_block([
    "MOV AX, 1234H   ; AX ← 1234H  (load constant 1234H into AX)",
    "MOV AL, 0FFH    ; AL ← FFH",
    "ADD BX, 0005H   ; BX ← BX + 5",
    "AND AL, 0FH     ; Mask lower nibble",
])

story += section("2. Register Addressing Mode")
story += body(
    "Both the source and destination operands are in <b>CPU registers</b>. "
    "This is the fastest addressing mode since no memory access is needed."
)
story += bullets([
    "Operand is in a register (AX, BX, CX, DX, SI, DI, SP, BP, AH, AL, etc.).",
    "Both operands in the same instruction must be the same size (both byte or both word).",
])
story += code_block([
    "MOV AX, BX     ; AX ← BX  (copy BX into AX)",
    "ADD DX, CX     ; DX ← DX + CX",
    "XCHG AH, BL    ; Swap AH and BL",
    "SUB AL, CL     ; AL ← AL - CL",
])

story += section("3. Direct Addressing Mode")
story += body(
    "The <b>effective address (EA)</b> of the operand is given explicitly as a constant value "
    "in the instruction. The CPU accesses memory at Physical Address = DS × 10H + EA."
)
story += code_block([
    "MOV AX, [1234H] ; AX ← Memory[DS:1234H]",
    "MOV AL, [3000H] ; AL ← Memory[DS:3000H]",
    "; If DS = 1000H:",
    ";   PA = 1000H × 10H + 3000H = 10000H + 3000H = 13000H",
    "MOV [2000H], BX ; Memory[DS:2000H] ← BX  (store to memory)",
])

story += section("4. Register Indirect Addressing Mode")
story += body(
    "The effective address is stored in a <b>register</b>. "
    "The register holds the offset, and the CPU adds the segment base to get the physical address. "
    "Only <b>BX, SI, and DI</b> can be used (not AX, CX, DX)."
)
story += code_block([
    "MOV AX, [BX]   ; EA = BX, PA = DS × 10H + BX",
    "MOV CX, [SI]   ; EA = SI, PA = DS × 10H + SI",
    "MOV DX, [DI]   ; EA = DI, PA = DS × 10H + DI",
    "; BP uses SS by default:",
    "MOV AX, [BP]   ; EA = BP, PA = SS × 10H + BP",
])
story += note(
    "BX, SI, DI default to DS. BP defaults to SS. "
    "A segment override prefix can change this: MOV AX, ES:[BX]"
)

story += section("5. Based (Register + Displacement) Addressing Mode")
story += body(
    "The effective address is computed by adding a <b>constant displacement</b> to a base register (BX or BP). "
    "Useful for accessing fields within a structure or array elements."
)
story += code_block([
    "MOV AX, [BX + 10H]  ; EA = BX + 10H",
    "MOV AX, 10H[BX]     ; Same as above (alternate syntax)",
    "MOV CX, [BP + 4]    ; EA = BP + 4 (accesses stack frame)",
    "; PA = DS × 10H + BX + 10H  (for BX form)",
    "; PA = SS × 10H + BP + 4    (for BP form)",
])

story += section("6. Indexed (Register + Displacement) Addressing Mode")
story += body(
    "Similar to based addressing, but uses <b>SI or DI</b> as the index register. "
    "Excellent for array traversal."
)
story += code_block([
    "MOV AX, [SI + 10H]  ; EA = SI + 10H",
    "MOV BX, [DI + 20H]  ; EA = DI + 20H",
    "; To access array element: SI = base, displacement = index × element_size",
])

story += section("7. Based Indexed Addressing Mode")
story += body(
    "The effective address combines a <b>base register (BX or BP)</b> + <b>index register (SI or DI)</b> "
    "+ optional displacement. This is the most flexible memory addressing mode."
)
story += code_block([
    "MOV AX, [BX + SI]           ; EA = BX + SI",
    "MOV AX, [BX + DI + 10H]    ; EA = BX + DI + 10H",
    "MOV AX, [BP + SI]           ; EA = BP + SI (uses SS)",
    "MOV AX, 5000H[BX][DI]      ; EA = BX + DI + 5000H (exam style)",
    "; PA = DS × 10H + BX + SI + displacement",
])

story += section("Addressing Mode Summary Table")
story += make_table(
    ["Mode", "Formula for EA", "Example", "Speed"],
    [
        ["Immediate", "Data is in instruction", "MOV AX, 1234H", "Very Fast"],
        ["Register", "Operand in register", "MOV AX, BX", "Fastest"],
        ["Direct", "EA = constant in instruction", "MOV AX, [1234H]", "Moderate"],
        ["Register Indirect", "EA = BX / SI / DI / BP", "MOV AX, [BX]", "Moderate"],
        ["Based", "EA = BX/BP + displacement", "MOV AX, [BX+10H]", "Moderate"],
        ["Indexed", "EA = SI/DI + displacement", "MOV AX, [SI+10H]", "Moderate"],
        ["Based Indexed", "EA = BX/BP + SI/DI + disp", "MOV AX, [BX+SI+10H]", "Slowest (most flexible)"],
    ],
    col_widths=[W*0.22, W*0.28, W*0.27, W*0.13]
)
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 7 – INSTRUCTION SET OVERVIEW
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 7", "Instruction Set – Overview & Categories")

story += body(
    "The 8086 instruction set contains over 100 instructions grouped into 6 categories. "
    "Each instruction consists of an <b>opcode</b> (what to do) and up to two <b>operands</b> (what to do it on)."
)
story += make_table(
    ["Category", "Purpose", "Key Instructions"],
    [
        ["1. Data Transfer", "Move data between registers, memory, and I/O ports", "MOV, XCHG, PUSH, POP, IN, OUT, LEA, LDS, LES"],
        ["2. Arithmetic", "Perform math operations", "ADD, ADC, SUB, SBB, MUL, IMUL, DIV, IDIV, INC, DEC, NEG, CMP, CBW, CWD"],
        ["3. Logical", "Bitwise logic and shift/rotate", "AND, OR, XOR, NOT, TEST, SHL/SAL, SHR, SAR, ROL, ROR, RCL, RCR"],
        ["4. String Manipulation", "Process arrays of bytes/words", "MOVS/MOVSB/MOVSW, CMPS, SCAS, LODS, STOS, REP, REPE, REPNE"],
        ["5. Processor Control", "Control CPU state and flags", "STC, CLC, CMC, STD, CLD, STI, CLI, NOP, HLT"],
        ["6. Control Transfer", "Change program flow (jumps/calls)", "JMP, Jcc (all conditionals), CALL, RET, LOOP, LOOPE, LOOPNE, INT, IRET"],
    ],
    col_widths=[W*0.22, W*0.28, W*0.50]
)
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 8 – DATA TRANSFER
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 8", "Data Transfer Instructions")

story += section("MOV — The Most Used Instruction")
story += body(
    "MOV copies data from source to destination. "
    "<b>The source and destination must be the same size.</b> "
    "MOV does NOT affect any flags."
)
story += make_table(
    ["Form", "Operation", "Example"],
    [
        ["MOV reg, reg", "reg1 ← reg2", "MOV AX, BX  ; AX ← BX"],
        ["MOV reg, mem", "reg ← Memory[EA]", "MOV AX, [1234H]  ; AX ← Mem[DS:1234H]"],
        ["MOV mem, reg", "Memory[EA] ← reg", "MOV [1234H], AX  ; Mem[DS:1234H] ← AX"],
        ["MOV reg, imm", "reg ← constant", "MOV AL, 0FFH  ; AL ← FFH"],
        ["MOV mem, imm", "Memory[EA] ← constant", "MOV BYTE PTR[BX], 05H"],
        ["MOV seg_reg, reg/mem", "Segment reg ← value", "MOV DS, AX  ; DS ← AX"],
    ],
    col_widths=[W*0.30, W*0.28, W*0.42]
)
story += important(
    "Restrictions on MOV: (1) Cannot MOV from memory to memory directly. "
    "(2) Cannot MOV an immediate value directly into a segment register. "
    "(3) Cannot MOV CS — CS can only be changed by JMP/CALL/RET."
)

story += section("XCHG — Exchange")
story += body("XCHG swaps the contents of two operands simultaneously. No flags affected.")
story += code_block([
    "XCHG AX, BX         ; Swaps AX and BX",
    "XCHG AL, BH         ; Swaps AL and BH",
    "XCHG AX, [1234H]   ; Swaps AX with memory location",
])

story += section("PUSH and POP — Stack Operations")
story += body(
    "The stack grows <b>downward</b> in memory. SP (Stack Pointer) always points to the TOP of the stack "
    "(the last item pushed). The stack is in the Stack Segment (SS)."
)
story += subsection("PUSH — Push to Stack")
story += code_block([
    "Operation: SP ← SP - 2",
    "           Memory[SS:SP+1] ← High byte of operand",
    "           Memory[SS:SP]   ← Low byte of operand",
    "",
    "PUSH AX         ; Push AX onto stack (SP decreases by 2)",
    "PUSH BX         ; Push BX",
    "PUSH CS         ; Push CS",
])
story += subsection("POP — Pop from Stack")
story += code_block([
    "Operation: Low byte  ← Memory[SS:SP]",
    "           High byte ← Memory[SS:SP+1]",
    "           SP ← SP + 2",
    "",
    "POP BX          ; Pop top of stack into BX (SP increases by 2)",
    "POP AX          ; Pop into AX",
])
story += note(
    "PUSH and POP always work with WORD (16-bit) values on the 8086. "
    "PUSH decrements SP by 2 (not 1) because words are 2 bytes."
)

story += section("IN and OUT — I/O Port Operations")
story += body(
    "Used for communication with peripheral devices (keyboard, display, serial port). "
    "The 8086 has a separate I/O address space (0000H to FFFFH = 64K ports)."
)
story += code_block([
    "; Fixed port address (0-255):",
    "IN  AL, 60H        ; Read byte from I/O port 60H into AL",
    "IN  AX, 60H        ; Read word from ports 60H-61H into AX",
    "OUT 60H, AL        ; Write AL to I/O port 60H",
    "",
    "; Variable port address (uses DX register):",
    "MOV DX, 7789H      ; Port address in DX",
    "IN  AL, DX         ; Read from port 7789H into AL",
    "OUT DX, AX         ; Write AX to port 7789H",
])
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 9 – ARITHMETIC
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 9", "Arithmetic Instructions")

story += section("ADD and ADC — Addition")
story += code_block([
    "ADD AX, BX         ; AX ← AX + BX   (sets CF, ZF, SF, OF, PF, AF)",
    "ADD AL, 05H        ; AL ← AL + 5",
    "ADD AX, [2000H]    ; AX ← AX + Memory[DS:2000H]",
    "",
    "ADC AX, BX         ; AX ← AX + BX + CF   (Add with Carry — for multi-word add)",
])
story += note(
    "Use ADC for multi-precision addition. Example: to add two 32-bit numbers stored as DX:AX and BX:CX: "
    "'ADD AX, CX' then 'ADC DX, BX'. The CF from the first ADD is automatically included in the second."
)

story += section("SUB and SBB — Subtraction")
story += code_block([
    "SUB AX, BX         ; AX ← AX - BX",
    "SUB AL, 03H        ; AL ← AL - 3",
    "SBB AX, BX         ; AX ← AX - BX - CF  (Subtract with Borrow)",
])

story += section("INC and DEC — Increment / Decrement")
story += code_block([
    "INC AX             ; AX ← AX + 1   (does NOT affect CF)",
    "INC BYTE PTR[BX]  ; Increment memory byte",
    "DEC CX             ; CX ← CX - 1   (does NOT affect CF)",
])
story += important("INC and DEC do NOT affect the Carry Flag (CF). This is unlike ADD/SUB.")

story += section("MUL and IMUL — Multiplication")
story += body("MUL = Unsigned multiplication.  IMUL = Signed multiplication.")
story += make_table(
    ["Instruction", "Operation", "Operand Size", "Result Location"],
    [
        ["MUL reg8/mem8", "AX ← AL × operand", "8-bit × 8-bit", "16-bit result in AX"],
        ["MUL reg16/mem16", "DX:AX ← AX × operand", "16-bit × 16-bit", "32-bit result in DX:AX"],
        ["IMUL reg8", "AX ← AL × operand (signed)", "8-bit × 8-bit (signed)", "16-bit result in AX"],
        ["IMUL reg16", "DX:AX ← AX × operand (signed)", "16-bit × 16-bit (signed)", "32-bit in DX:AX"],
    ],
    col_widths=[W*0.27, W*0.28, W*0.23, W*0.22]
)
story += code_block([
    "MOV AL, 05H",
    "MOV BL, 03H",
    "MUL BL          ; AX = AL × BL = 5 × 3 = 15 = 000FH",
    "",
    "MOV AX, 0100H",
    "MOV CX, 0010H",
    "MUL CX          ; DX:AX = AX × CX = 100H × 10H = 1000H  →  DX=0000H, AX=1000H",
])

story += section("DIV and IDIV — Division")
story += make_table(
    ["Instruction", "Dividend", "Divisor", "Quotient", "Remainder"],
    [
        ["DIV reg8/mem8", "AX (16-bit)", "8-bit operand", "AL", "AH"],
        ["DIV reg16/mem16", "DX:AX (32-bit)", "16-bit operand", "AX", "DX"],
        ["IDIV reg8", "AX (signed)", "8-bit (signed)", "AL (signed)", "AH"],
        ["IDIV reg16", "DX:AX (signed)", "16-bit (signed)", "AX (signed)", "DX"],
    ],
    col_widths=[W*0.25, W*0.20, W*0.15, W*0.17, W*0.23]
)
story += code_block([
    "MOV AX, 0013H   ; AX = 19 (dividend)",
    "MOV BL, 04H     ; BL = 4 (divisor)",
    "DIV BL          ; AL = 19 / 4 = 4 (quotient), AH = 19 mod 4 = 3 (remainder)",
])

story += section("CMP — Compare")
story += body(
    "CMP performs a subtraction (Destination - Source) but <b>does not store the result</b>. "
    "It only sets the flags. Used before conditional jump instructions."
)
story += code_block([
    "CMP AX, BX      ; Compute AX - BX, set flags, discard result",
    "CMP AL, 80H     ; Compare AL with 80H",
    "; After CMP, use conditional jumps:",
    "JE  label       ; Jump if AX == BX  (ZF=1)",
    "JG  label       ; Jump if AX >  BX  (signed)",
    "JA  label       ; Jump if AX >  BX  (unsigned)",
])
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 10 – LOGICAL
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 10", "Logical Instructions – Shift & Rotate")

story += section("AND, OR, XOR, NOT, TEST")
story += make_table(
    ["Instruction", "Operation", "Common Use", "Example"],
    [
        ["AND dst, src", "dst ← dst AND src (bit-by-bit)", "Mask bits, clear specific bits", "AND AL, 0FH  ; keep low nibble only"],
        ["OR  dst, src", "dst ← dst OR src", "Set specific bits", "OR  AL, 80H  ; set bit 7"],
        ["XOR dst, src", "dst ← dst XOR src", "Toggle bits, clear register (XOR AX,AX)", "XOR AX, AX  ; AX ← 0 (fast clear)"],
        ["NOT dst", "dst ← NOT dst (invert all bits)", "1's complement", "NOT AL       ; invert all bits"],
        ["TEST dst, src", "Compute dst AND src, set flags, DISCARD result", "Check specific bits without modifying", "TEST AL, 01H ; check if bit 0 is set"],
    ],
    col_widths=[W*0.22, W*0.25, W*0.25, W*0.28]
)
story += keypoint(
    "XOR reg, reg is the fastest way to clear a register to 0. "
    "TEST is like AND but doesn't store the result — just checks bits using ZF."
)

story += section("Shift Instructions")
story += body(
    "Shift instructions move bits left or right. Shifting left multiplies by 2, shifting right divides by 2."
)
story += make_table(
    ["Instruction", "Direction", "What enters from opposite side", "CF receives", "Example"],
    [
        ["SHL / SAL", "Left", "0 enters from right (LSB)", "Ejected MSB", "SHL AL, 1  ; AL × 2"],
        ["SHR", "Right", "0 enters from left (MSB)", "Ejected LSB", "SHR AX, 1  ; AX ÷ 2 (unsigned)"],
        ["SAR", "Right", "Sign bit replicated (MSB stays)", "Ejected LSB", "SAR BX, 1  ; BX ÷ 2 (signed)"],
    ],
    col_widths=[W*0.20, W*0.13, W*0.33, W*0.15, W*0.19]
)
story += code_block([
    "MOV AL, 0F0H    ; AL = 1111 0000",
    "SHL AL, 1       ; AL = 1110 0000, CF = 1  (MSB ejected)",
    "SHR AL, 2       ; AL = 0011 1000, CF = 0",
    "SAR AL, 1       ; AL = 0001 1100 (sign = 0, so 0 enters)",
    "",
    "; For multiple shifts, put count in CL:",
    "MOV CL, 4",
    "SHL AX, CL      ; AX shifted left 4 positions (multiply by 16)",
])

story += section("Rotate Instructions")
story += body(
    "Rotate instructions are like shifts, but instead of losing the ejected bit, "
    "it wraps around to the other end."
)
story += make_table(
    ["Instruction", "Full Name", "Operation Description", "Example"],
    [
        ["ROL", "Rotate Left", "MSB → CF and also → LSB (wraps)", "ROL AL, 1"],
        ["ROR", "Rotate Right", "LSB → CF and also → MSB (wraps)", "ROR AL, 1"],
        ["RCL", "Rotate Left through Carry", "MSB → CF, old CF → LSB (9-bit rotation)", "RCL AL, 1"],
        ["RCR", "Rotate Right through Carry", "LSB → CF, old CF → MSB (9-bit rotation)", "RCR AL, 1"],
    ],
    col_widths=[W*0.10, W*0.22, W*0.40, W*0.15]
)
story += code_block([
    "; ROL Example:",
    "MOV AL, 10110001B  ; AL = B1H",
    "ROL AL, 1          ; AL = 01100011B = 63H, CF = 1  (MSB wrapped to LSB)",
    "",
    "; RCL Example (Carry flag participates):",
    "STC                ; CF = 1",
    "MOV AL, 01010101B  ; AL = 55H",
    "RCL AL, 1          ; AL = 10101011B = ABH, CF = 0  (old CF→LSB, MSB→CF)",
])
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 11 – STRING INSTRUCTIONS
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 11", "String Manipulation Instructions")

story += body(
    "String instructions operate on sequences (arrays) of bytes or words in memory. "
    "They use SI as the source pointer (in DS) and DI as the destination pointer (in ES). "
    "After each operation, SI and DI are automatically updated."
)
story += note(
    "Before string operations: (1) Initialize SI to source offset in DS. "
    "(2) Initialize DI to destination offset in ES. "
    "(3) Set CX to count (number of elements). "
    "(4) Clear DF with CLD for forward processing (increment) or STD for backward (decrement)."
)

story += section("Direction Flag (DF) and Auto-Update")
story += make_table(
    ["DF Value", "SI/DI Auto-Update", "Processing Direction"],
    [
        ["DF = 0 (CLD)", "Increment by 1 (byte) or 2 (word) after each operation", "Forward (low address → high address)"],
        ["DF = 1 (STD)", "Decrement by 1 (byte) or 2 (word) after each operation", "Backward (high address → low address)"],
    ],
    col_widths=[W*0.18, W*0.47, W*0.35]
)

story += section("REP Prefix")
story += body(
    "REP (Repeat) is used before string instructions to repeat the operation CX times. "
    "CX is automatically decremented after each iteration."
)
story += make_table(
    ["Prefix", "Condition to Continue"],
    [
        ["REP", "CX ≠ 0 (repeat until CX = 0)"],
        ["REPE / REPZ", "CX ≠ 0 AND ZF = 1 (repeat while equal/zero)"],
        ["REPNE / REPNZ", "CX ≠ 0 AND ZF = 0 (repeat while not equal/not zero)"],
    ],
    col_widths=[W*0.28, W*0.72]
)

story += section("String Instructions Reference")
story += make_table(
    ["Instruction", "Byte Form", "Word Form", "Operation"],
    [
        ["MOVS", "MOVSB", "MOVSW", "ES:[DI] ← DS:[SI] ; then SI±1, DI±1"],
        ["CMPS", "CMPSB", "CMPSW", "DS:[SI] - ES:[DI], set flags ; then SI±1, DI±1"],
        ["SCAS", "SCASB", "SCASW", "AL/AX - ES:[DI], set flags ; then DI±1"],
        ["LODS", "LODSB", "LODSW", "AL ← DS:[SI] ; then SI±1"],
        ["STOS", "STOSB", "STOSW", "ES:[DI] ← AL/AX ; then DI±1"],
    ],
    col_widths=[W*0.15, W*0.14, W*0.14, W*0.57]
)

story += section("Examples")
story += subsection("Block Transfer (Copy 8 bytes from E000H to B001H):")
story += code_block([
    "; Transfer 8 bytes from E000H to B001H",
    "MOV AX, SEG_SOURCE   ; Set up source segment",
    "MOV DS, AX",
    "MOV SI, 0E000H       ; Source offset",
    "MOV AX, SEG_DEST",
    "MOV ES, AX",
    "MOV DI, 0B001H       ; Destination offset",
    "MOV CX, 8            ; Count = 8 bytes",
    "CLD                  ; DF=0 → forward (increment SI, DI)",
    "REP MOVSB            ; Repeat: ES:[DI] ← DS:[SI], SI++, DI++, CX--",
])
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 12 – PROCESSOR CONTROL
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 12", "Processor Control Instructions")

story += body(
    "These instructions control the CPU state, flags, and operation rather than manipulating data."
)
story += make_table(
    ["Mnemonic", "Full Name", "Operation", "Flags Affected"],
    [
        ["STC", "Set Carry", "CF ← 1", "CF = 1"],
        ["CLC", "Clear Carry", "CF ← 0", "CF = 0"],
        ["CMC", "Complement Carry", "CF ← NOT CF", "CF toggled"],
        ["STD", "Set Direction", "DF ← 1", "DF = 1"],
        ["CLD", "Clear Direction", "DF ← 0", "DF = 0"],
        ["STI", "Set Interrupt Enable", "IF ← 1 (enable INTR)", "IF = 1"],
        ["CLI", "Clear Interrupt Enable", "IF ← 0 (disable INTR)", "IF = 0"],
        ["NOP", "No Operation", "PC ← PC + 1 (just wastes a cycle)", "None"],
        ["HLT", "Halt", "CPU stops, waits for interrupt or reset", "None"],
    ],
    col_widths=[W*0.12, W*0.22, W*0.42, W*0.24]
)
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 13 – CONTROL TRANSFER
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 13", "Control Transfer Instructions")

story += section("JMP — Unconditional Jump")
story += body(
    "JMP transfers control to a specified address without any condition. "
    "The IP (and possibly CS) are loaded with the new address."
)
story += make_table(
    ["Type", "Name", "Range", "Operation"],
    [
        ["SHORT", "Short Jump (intrasegment)", "−128 to +127 bytes from next IP", "IP ← IP + 8-bit displacement"],
        ["NEAR", "Near Jump (intrasegment)", "±32 KB within same segment", "IP ← target offset"],
        ["FAR", "Far Jump (intersegment)", "Anywhere in 1 MB", "CS ← new segment, IP ← new offset"],
        ["Indirect", "Register/Memory Indirect", "Target in register or memory", "IP ← [register] or IP ← [memory]"],
    ],
    col_widths=[W*0.13, W*0.26, W*0.24, W*0.37]
)
story += code_block([
    "JMP label           ; Near jump to label",
    "JMP FAR PTR label   ; Far jump (changes CS and IP)",
    "JMP BX              ; Indirect jump — IP ← BX",
    "JMP [BX]            ; Memory indirect — IP ← Memory[DS:BX]",
])

story += section("Conditional Jump Instructions")
story += body(
    "Conditional jumps test the flag register and jump only if the condition is true. "
    "They are always SHORT jumps (−128 to +127 bytes)."
)
story += make_table(
    ["Mnemonic", "Condition", "Flag(s) Tested", "Used After CMP for..."],
    [
        ["JE / JZ",   "Equal / Zero",           "ZF = 1",             "A == B"],
        ["JNE / JNZ", "Not Equal / Not Zero",    "ZF = 0",             "A != B"],
        ["JG / JNLE", "Greater (signed)",         "ZF=0 AND SF=OF",     "A > B (signed)"],
        ["JGE / JNL", "Greater or Equal (signed)","SF = OF",            "A >= B (signed)"],
        ["JL / JNGE", "Less (signed)",            "SF ≠ OF",            "A < B (signed)"],
        ["JLE / JNG", "Less or Equal (signed)",   "ZF=1 OR SF≠OF",      "A <= B (signed)"],
        ["JA / JNBE", "Above (unsigned)",         "CF=0 AND ZF=0",      "A > B (unsigned)"],
        ["JAE / JNB", "Above or Equal (unsigned)","CF = 0",             "A >= B (unsigned)"],
        ["JB / JNAE", "Below (unsigned)",         "CF = 1",             "A < B (unsigned)"],
        ["JBE / JNA", "Below or Equal (unsigned)","CF=1 OR ZF=1",       "A <= B (unsigned)"],
        ["JC",        "Carry",                    "CF = 1",             "Carry occurred"],
        ["JNC",       "No Carry",                 "CF = 0",             "No carry"],
        ["JS",        "Sign (negative)",          "SF = 1",             "Result is negative"],
        ["JNS",       "No Sign (positive)",       "SF = 0",             "Result is positive"],
        ["JO",        "Overflow",                 "OF = 1",             "Signed overflow"],
        ["JNO",       "No Overflow",              "OF = 0",             "No overflow"],
        ["JP / JPE",  "Parity Even",              "PF = 1",             "Even number of 1s"],
        ["JNP / JPO", "Parity Odd",               "PF = 0",             "Odd number of 1s"],
    ],
    col_widths=[W*0.16, W*0.24, W*0.20, W*0.40]
)

story += section("CALL and RET — Subroutine Instructions")
story += body(
    "CALL transfers execution to a subroutine (procedure) and saves the return address on the stack. "
    "RET retrieves the return address and resumes execution at the calling point."
)
story += subsection("NEAR CALL (same segment):")
story += code_block([
    "CALL label",
    "; Micro-operations:",
    "; SP ← SP - 2",
    "; Memory[SS:SP] ← IP  (save return address = offset of next instruction)",
    "; IP ← offset of label",
])
story += subsection("FAR CALL (different segment):")
story += code_block([
    "CALL FAR PTR label",
    "; SP ← SP - 2  ;  Memory[SS:SP] ← CS  (save CS first)",
    "; SP ← SP - 2  ;  Memory[SS:SP] ← IP  (then save IP)",
    "; CS ← new segment, IP ← new offset",
])
story += subsection("RET (Near Return):")
story += code_block([
    "RET",
    "; IP ← Memory[SS:SP]",
    "; SP ← SP + 2",
])
story += subsection("RETF (Far Return):")
story += code_block([
    "RETF",
    "; IP ← Memory[SS:SP]  ;  SP ← SP + 2",
    "; CS ← Memory[SS:SP]  ;  SP ← SP + 2",
])

story += section("LOOP Instruction")
story += code_block([
    "LOOP label    ; CX-- and if CX != 0, jump to label",
    "LOOPE label   ; CX-- and if CX != 0 AND ZF = 1, jump",
    "LOOPNE label  ; CX-- and if CX != 0 AND ZF = 0, jump",
    "",
    "; Example: sum 10 numbers",
    "MOV CX, 10",
    "XOR AX, AX",
    "SUM: ADD AX, [SI]",
    "     INC SI",
    "     INC SI",
    "     LOOP SUM   ; CX--, jump back if CX != 0",
])
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 14 – ASSEMBLY PROGRAMMING EXAMPLES
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 14", "Assembly Language Programming Examples")

story += section("Example 1: Add Two 8-bit Numbers")
story += code_block([
    "; Problem: Add numbers at 1000H and 1001H, store result at 1002H",
    "MOV AL, [1000H]   ; AL ← first number",
    "ADD AL, [1001H]   ; AL ← AL + second number",
    "MOV [1002H], AL   ; Store result",
    "HLT",
])

story += section("Example 2: Block Transfer (Forward)")
story += code_block([
    "; Copy 8 bytes from E000H to B001H",
    "MOV SI, 0E000H    ; Source address",
    "MOV DI, 0B001H    ; Destination address",
    "MOV CX, 8         ; Count",
    "CLD               ; Forward direction",
    "NEXT: MOV AL, [SI]",
    "      MOV [DI], AL",
    "      INC SI",
    "      INC DI",
    "      LOOP NEXT",
    "HLT",
])

story += section("Example 3: Reverse Order Transfer")
story += code_block([
    "; Transfer 16 bytes from 1000H-100FH to 2001H-200FH in REVERSE",
    "MOV SI, 1000H     ; Source: start of source block",
    "MOV DI, 200FH     ; Destination: start at END of destination block",
    "MOV CX, 16",
    "NEXT: MOV AL, [SI]",
    "      MOV [DI], AL",
    "      INC SI      ; Move SI forward",
    "      DEC DI      ; Move DI backward (reverse fill)",
    "      LOOP NEXT",
    "HLT",
])

story += section("Example 4: Find Maximum Value in Array")
story += code_block([
    "; Find max among 5 values starting at 2000H:3000H",
    "MOV SI, 3000H       ; Point to first element",
    "MOV CX, 5           ; Count",
    "MOV AL, [SI]        ; Assume first element is max",
    "INC SI",
    "DEC CX",
    "NEXT: CMP AL, [SI]",
    "      JAE NO_UPDATE  ; If AL >= [SI], skip update",
    "      MOV AL, [SI]   ; New max found",
    "NO_UPDATE:",
    "      INC SI",
    "      LOOP NEXT",
    "MOV [3010H], AL     ; Store maximum",
    "HLT",
])

story += section("Example 5: Sorting (Bubble Sort Ascending)")
story += code_block([
    "; Sort 5 8-bit numbers at 3000H:4000H in ascending order",
    "OUTER: MOV CX, 4         ; Outer loop: 4 passes",
    "PASS:  MOV SI, 4000H",
    "       MOV DX, CX        ; Save outer count",
    "INNER: MOV AL, [SI]",
    "       CMP AL, [SI+1]",
    "       JBE NO_SWAP       ; If AL <= next, no swap",
    "       XCHG AL, [SI+1]",
    "       MOV [SI], AL",
    "NO_SWAP:",
    "       INC SI",
    "       LOOP INNER",
    "       MOV CX, DX",
    "       LOOP OUTER",
    "HLT",
])

story += section("Example 6: Factorial of N")
story += code_block([
    "; Calculate factorial of 6",
    "MOV CX, 6         ; Counter = N",
    "MOV AX, 0001H     ; AX = 1 (result accumulator)",
    "FACT: MUL CX      ; AX = AX × CX  (for 16-bit CX: result in DX:AX)",
    "      DEC CX",
    "      JNZ FACT     ; Repeat until CX = 0",
    "; AX = 6! = 720 = 02D0H",
    "MOV [2002H], AH   ; Store high byte",
    "MOV [2003H], AL   ; Store low byte",
    "HLT",
])

story += section("Example 7: Average of N Numbers")
story += code_block([
    "; Find average of 100 16-bit numbers starting at DS:2000H",
    "MOV SI, 2000H     ; Source pointer",
    "MOV CX, 100       ; Count",
    "XOR AX, AX        ; AX = 0 (sum accumulator low)",
    "XOR DX, DX        ; DX = 0 (sum accumulator high for large sums)",
    "SUM_LOOP:",
    "      ADD AX, [SI]   ; Add current element",
    "      ADC DX, 0       ; Add carry to high word",
    "      INC SI",
    "      INC SI          ; Move to next word (2 bytes)",
    "      LOOP SUM_LOOP",
    "MOV BX, 100",
    "DIV BX              ; AX = sum / 100 (average), DX = remainder",
    "MOV [3000H], AX     ; Store average",
    "HLT",
])

story += section("Example 8: Battery Monitoring (Conditional Store)")
story += code_block([
    "; Add voltages at 3000H and 3001H.",
    "; If result > 80H → store 01H at 3003H, else store 10H",
    "MOV AL, [3000H]       ; Load first voltage",
    "ADD AL, [3001H]       ; Add second voltage",
    "MOV [3002H], AL       ; Store sum",
    "CMP AL, 80H           ; Compare with threshold 80H",
    "JA  HIGH_VOLT         ; Jump if AL > 80H (unsigned above)",
    "MOV BYTE PTR[3003H], 10H   ; Normal voltage",
    "JMP DONE",
    "HIGH_VOLT:",
    "MOV BYTE PTR[3003H], 01H   ; High voltage flag",
    "DONE: HLT",
])

story += section("Example 9: Check Odd/Even and Find Max Odd Number")
story += code_block([
    "; Array of 8 values. Find max among odd numbers.",
    "; Store result at output memory location.",
    "MOV SI, [INPUT_ARRAY]",
    "MOV CX, 8",
    "XOR BL, BL              ; BL = current max odd = 0",
    "LOOP_START:",
    "    MOV AL, [SI]",
    "    TEST AL, 01H         ; Test bit 0: ZF=1 if even, ZF=0 if odd",
    "    JZ  NOT_ODD          ; If ZF=1 (even), skip",
    "    CMP AL, BL           ; Is this odd number > current max?",
    "    JBE NOT_ODD",
    "    MOV BL, AL           ; Update max odd",
    "NOT_ODD:",
    "    INC SI",
    "    LOOP LOOP_START",
    "MOV [MAX_ODD], BL        ; Store result",
    "HLT",
])
story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════
# CHAPTER 15 – KEY FORMULAS & EXAM TIPS
# ══════════════════════════════════════════════════════════════════════
story += chapter_header("Chapter 15", "Key Formulas, Exam Tips & Quick Reference")

story += section("Essential Formulas")
story += make_table(
    ["Formula", "Value / Result"],
    [
        ["Physical Address", "Segment × 10H + Offset"],
        ["Total memory addressable", "2²⁰ = 1,048,576 bytes = 1 MB"],
        ["Segment size", "2¹⁶ = 65,536 bytes = 64 KB"],
        ["Number of segments", "2²⁰ ÷ 2¹⁶ = 16 segments (overlapping)"],
        ["IVT address for interrupt type N", "N × 4 (each entry = 4 bytes: 2 offset + 2 segment)"],
        ["Stack grows", "Downward (toward lower addresses); SP decrements on PUSH"],
        ["8-bit MUL result", "AX = AL × operand"],
        ["16-bit MUL result", "DX:AX = AX × operand (32-bit result)"],
        ["8-bit DIV", "Dividend in AX → Quotient: AL, Remainder: AH"],
        ["16-bit DIV", "Dividend in DX:AX → Quotient: AX, Remainder: DX"],
        ["PUSH/POP size", "Always 16-bit (word) on 8086; SP changes by ±2"],
    ],
    col_widths=[W*0.40, W*0.60]
)

story += section("Flag Quick Reference")
story += make_table(
    ["Instruction", "CF", "ZF", "SF", "OF", "PF", "AF"],
    [
        ["ADD / SUB", "✓", "✓", "✓", "✓", "✓", "✓"],
        ["INC / DEC", "—", "✓", "✓", "✓", "✓", "✓"],
        ["MUL / IMUL", "✓", "×", "×", "✓", "×", "×"],
        ["DIV / IDIV", "×", "×", "×", "×", "×", "×"],
        ["AND/OR/XOR/NOT", "0", "✓", "✓", "0", "✓", "×"],
        ["CMP", "✓", "✓", "✓", "✓", "✓", "✓"],
        ["MOV / XCHG", "—", "—", "—", "—", "—", "—"],
        ["SHL/SHR/SAR", "✓", "✓", "✓", "✓", "✓", "×"],
        ["ROL/ROR", "✓", "—", "—", "✓(by 1)", "—", "—"],
        ["RCL/RCR", "✓", "—", "—", "✓(by 1)", "—", "—"],
    ],
    col_widths=[W*0.28, W*0.09, W*0.09, W*0.09, W*0.09, W*0.09, W*0.09]
)
story += body("✓ = affected/set, — = not affected, 0 = cleared to 0, × = undefined")

story += section("Common Exam Question Types & How to Approach Them")

story += subsection("1. Physical Address Calculation")
story += bullets([
    "Use: PA = Segment × 10H + Offset",
    "Remember: Multiply segment by 16 (append a 0 in hex)",
    "Example: CS=4232H, IP=1292H → PA = 42320H + 1292H = 435B2H",
])

story += subsection("2. Flag Register After Instruction Sequence")
story += bullets([
    "Execute each instruction mentally, tracking register values.",
    "After arithmetic: check CF (carry out), ZF (result=0?), SF (MSB=1?), OF (overflow?).",
    "Helpful: Write out binary for small values and trace manually.",
])

story += subsection("3. Assembly Program Writing")
story += bullets([
    "Identify: What data to input, what operation to do, where to store output.",
    "Use MOV to load, arithmetic instructions to compute, CMP+JMP for conditions, LOOP for repetition.",
    "For arrays: Use SI as pointer, INC SI / ADD SI,2 to advance, CX as counter with LOOP.",
])

story += subsection("4. IVT (Interrupt Vector Table) Problems")
story += bullets([
    "IVT starts at 0000H:0000H (physical 00000H).",
    "Each entry is 4 bytes: [Offset_Low, Offset_High, Segment_Low, Segment_High].",
    "Address of entry for interrupt type N = N × 4.",
    "Example: Interrupt 46H → IVT address = 46H × 4 = 118H.",
])

story += section("Important Rules to Remember")
story += make_table(
    ["Rule", "Details"],
    [
        ["MOV restrictions", "Cannot: mem→mem, immediate→seg_reg, modify CS directly"],
        ["Segment override", "Use ES:, CS:, SS: prefix to override default segment"],
        ["LOOP uses CX", "LOOP automatically uses CX as counter; always initialize CX first"],
        ["CMP vs SUB", "CMP does subtraction but discards result; only sets flags"],
        ["TEST vs AND", "TEST does AND but discards result; only sets ZF/SF/PF"],
        ["Signed vs Unsigned jumps", "JG/JL for signed; JA/JB for unsigned comparisons"],
        ["String DI uses ES", "MOVS/STOS destination ALWAYS uses ES:DI, not DS:DI"],
        ["Stack alignment", "Stack operations always 16-bit (word); SP always even"],
        ["PUSH decrements SP", "SP decremented BEFORE writing; POP increments AFTER reading"],
    ],
    col_widths=[W*0.30, W*0.70]
)

story += section("Addressing Modes – Quick Pattern Recognition")
story += make_table(
    ["Instruction Pattern", "Addressing Mode", "EA Calculation"],
    [
        ["MOV AX, 1234H", "Immediate", "N/A (data in instruction)"],
        ["MOV AX, BX", "Register", "N/A (register to register)"],
        ["MOV AX, [1234H]", "Direct", "EA = 1234H"],
        ["MOV AX, [BX]", "Register Indirect", "EA = BX"],
        ["MOV AX, [BX+10H]", "Based", "EA = BX + 10H"],
        ["MOV AX, [SI+20H]", "Indexed", "EA = SI + 20H"],
        ["MOV AX, [BX+SI]", "Based Indexed", "EA = BX + SI"],
        ["MOV AX, 10H[BX][DI]", "Based Indexed + Disp", "EA = BX + DI + 10H"],
    ],
    col_widths=[W*0.32, W*0.26, W*0.42]
)
story.append(PageBreak())

# ── Final summary card ────────────────────────────────────────────────
story += chapter_header("Summary", "8086 Quick Reference Card")

sum_data = [
    [Paragraph("Registers (14 total)", S("sh", fontSize=11, textColor=DARK_BLUE, fontName="Helvetica-Bold")),
     Paragraph("Memory Segmentation", S("sh", fontSize=11, textColor=DARK_BLUE, fontName="Helvetica-Bold"))],
    [Paragraph(
        "<b>General:</b> AX, BX, CX, DX (each split into H/L)<br/>"
        "<b>Segment:</b> CS, DS, SS, ES<br/>"
        "<b>Index:</b> SI (source), DI (destination)<br/>"
        "<b>Pointer:</b> SP (stack), BP (base)<br/>"
        "<b>Special:</b> IP (instruction), FLAGS",
        S("sc", fontSize=9, fontName="Helvetica", leading=14)),
     Paragraph(
        "<b>PA = Segment × 10H + Offset</b><br/>"
        "• CS:IP → Code (next instruction)<br/>"
        "• DS:BX/SI/DI → Data<br/>"
        "• SS:SP → Stack top<br/>"
        "• ES:DI → String destination<br/>"
        "• Address range: 00000H–FFFFFH = 1 MB",
        S("sc2", fontSize=9, fontName="Helvetica", leading=14))],
]
st3 = Table(sum_data, colWidths=[W*0.50, W*0.50])
st3.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),LIGHT_BLUE),
    ("BACKGROUND",(0,1),(-1,-1),GREY_BG),
    ("BOX",(0,0),(-1,-1),1,BORDER_GREY),
    ("INNERGRID",(0,0),(-1,-1),0.5,BORDER_GREY),
    ("TOPPADDING",(0,0),(-1,-1),7),("BOTTOMPADDING",(0,0),(-1,-1),7),
    ("LEFTPADDING",(0,0),(-1,-1),8),("RIGHTPADDING",(0,0),(-1,-1),8),
    ("VALIGN",(0,0),(-1,-1),"TOP"),
]))
story += [st3, Spacer(1,8)]

sum_data2 = [
    [Paragraph("Status Flags", S("sh", fontSize=11, textColor=DARK_BLUE, fontName="Helvetica-Bold")),
     Paragraph("Key Instructions", S("sh", fontSize=11, textColor=DARK_BLUE, fontName="Helvetica-Bold"))],
    [Paragraph(
        "<b>CF</b> – Carry/Borrow from MSB<br/>"
        "<b>ZF</b> – Result = 0<br/>"
        "<b>SF</b> – MSB = 1 (negative)<br/>"
        "<b>OF</b> – Signed overflow (C7 XOR C6)<br/>"
        "<b>PF</b> – Even parity in result<br/>"
        "<b>AF</b> – Carry from bit 3→4 (BCD)",
        S("sc", fontSize=9, fontName="Helvetica", leading=14)),
     Paragraph(
        "<b>Data:</b> MOV, XCHG, PUSH, POP, IN, OUT<br/>"
        "<b>Arith:</b> ADD, SUB, MUL, DIV, INC, DEC, CMP<br/>"
        "<b>Logic:</b> AND, OR, XOR, NOT, TEST<br/>"
        "<b>Shift:</b> SHL, SHR, SAR; <b>Rotate:</b> ROL, ROR, RCL, RCR<br/>"
        "<b>String:</b> MOVSB, CMPSB, LODSB, STOSB (with REP)<br/>"
        "<b>Jump:</b> JMP, JE, JNE, JG, JL, JA, JB, CALL, RET",
        S("sc2", fontSize=9, fontName="Helvetica", leading=14))],
]
st4 = Table(sum_data2, colWidths=[W*0.40, W*0.60])
st4.setStyle(TableStyle([
    ("BACKGROUND",(0,0),(-1,0),LIGHT_BLUE),
    ("BACKGROUND",(0,1),(-1,-1),GREY_BG),
    ("BOX",(0,0),(-1,-1),1,BORDER_GREY),
    ("INNERGRID",(0,0),(-1,-1),0.5,BORDER_GREY),
    ("TOPPADDING",(0,0),(-1,-1),7),("BOTTOMPADDING",(0,0),(-1,-1),7),
    ("LEFTPADDING",(0,0),(-1,-1),8),("RIGHTPADDING",(0,0),(-1,-1),8),
    ("VALIGN",(0,0),(-1,-1),"TOP"),
]))
story += [st4, Spacer(1,10)]

story += important(
    "Most frequent exam topics: Physical Address Calculation, Addressing Modes, "
    "Flag Register behavior after instructions, Writing ALP for sorting/searching/average, "
    "PUSH/POP and stack operations, CALL/RET micro-operations."
)

# Build PDF
doc.build(story)
print("PDF created successfully!")