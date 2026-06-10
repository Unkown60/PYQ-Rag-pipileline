data = [
    {
        "question": "The 16 data bytes are stored from memory location 1000H to 100FH. Write 8086 assembly language programming (ALP) to transfer the data byte in reverse order to the new memory location 2001H to 200FH.",
        "answer": "Use a loop with SI pointing to source (1000H), DI to destination (200FH), decrement DI, increment SI, and use MOV to transfer bytes in reverse order.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Data Transfer",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "reverse order",
            "memory transfer",
            "loop"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Draw and describe the functional block diagram of 8086 microprocessor and describe instructional queue in detail.",
        "answer": "8086 has BIU and EU units. BIU fetches instructions into a 6-byte queue while EU executes them, enabling pipelining and parallel operation.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Microprocessor Architecture",
        "subtopic": "8086 Block Diagram",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "BIU",
            "EU",
            "instruction queue",
            "pipelining"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What are the different addressing modes used in the 8086 microprocessor? Discuss each with a suitable example.",
        "answer": "Register, immediate, direct, indirect, indexed, based, based indexed addressing modes. Example: MOV AX, [SI] uses indexed addressing.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Addressing Modes",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "addressing modes",
            "8086",
            "register",
            "immediate",
            "indexed"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the concept of segmented memory? What are its advantages?",
        "answer": "Segmented memory divides memory into segments (code, data, stack, extra). Advantages include modular programming, protection, and memory addressing beyond 64KB.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Memory Organization",
        "subtopic": "Segmentation",
        "type": "theory",
        "marks": 10,
        "difficulty": "easy",
        "keywords": [
            "segmented memory",
            "8086",
            "CS",
            "DS",
            "advantages"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Draw the architectural representation of the 8086 microprocessor. Discuss the functions performed by the Bus interface unit and an Execution unit. Calculate the Physical address. The value of Code Segment (CS) Register is 4042H and the value of different offsets is as follows: BX: 2025H, IP: 0580H, DI: 4247H. Calculate the effective address of the memory location pointed by the CS register.",
        "answer": "Physical address = CS × 10H + offset. For CS=4042H, IP=0580H: PA = 40420H + 0580H = 409A0H. BIU fetches instructions; EU executes them.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Microprocessor Architecture",
        "subtopic": "Physical Address Calculation",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "BIU",
            "EU",
            "physical address",
            "segment offset"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the various addressing modes used for sequential flow control of instructions in 8086 microprocessor with suitable examples.",
        "answer": "Intrasegment direct (short, near), intersegment (far) jumps. Example: JMP 0200H (direct), JMP FAR PTR label (intersegment).",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Control Transfer Addressing",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "addressing modes",
            "flow control",
            "8086",
            "jump",
            "sequential"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "The 8 data bytes are stored from memory location E000H to E007H. Write 8086 assembly language programming (ALP) to transfer the block of data to the new location B001H to B008H.",
        "answer": "Use SI=E000H, DI=B001H, CX=8, and REP MOVSB to transfer the block from source to destination.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Block Transfer",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "block transfer",
            "MOVSB",
            "memory"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the instructions used in the following program and describe the result of each of the instructions. MOV AL, 69H; MOV BH, 85H; AND AL, BH; MUL BL; MOV DI, 505BH; MOV [DI], AL; INC DI; MOV [DI], AH; XOR BH, AH",
        "answer": "MOV loads data, AND performs bitwise AND, MUL multiplies AL by BL, MOV stores result in memory, INC increments DI, XOR performs XOR operation.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Instruction Execution",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "MOV",
            "AND",
            "MUL",
            "XOR",
            "instruction"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "What is the role of segment registers in 8086 microprocessor architecture? Explain different segment registers with neat architectural diagram. If the code segment is started with 2034H address and the offset address is F231H, what is the value of physical address.",
        "answer": "Segment registers (CS, DS, SS, ES) point to memory segments. Physical address = 2034H × 10H + F231H = 2F571H.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Microprocessor Architecture",
        "subtopic": "Segment Registers",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "segment registers",
            "8086",
            "CS",
            "DS",
            "physical address"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the status of each register and corresponding status flags after execution of each instruction of the following program: MOV AX, 1000H; MOV CX, 2000H; RCL AX, 4; MOV BX, CX; RCR BX, 3; ADD AX, BX",
        "answer": "MOV loads values, RCL rotates left through carry, RCR rotates right through carry, ADD adds values. Flags (CF, ZF, SF) update based on operations.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Flag Register Updates",
        "type": "numerical",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "8086",
            "flags",
            "RCL",
            "RCR",
            "register status"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Write a program to sort five 8-bit numbers stored in a data array in ascending order using 8086 assembly language programming.",
        "answer": "Use nested loops to compare and swap elements using CMP and XCHG instructions until the array is sorted in ascending order.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Sorting",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "sorting",
            "ascending order",
            "loop"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain different addressing modes of 8086 microprocessors with suitable examples.",
        "answer": "Register, immediate, direct, register indirect, indexed, based, based indexed addressing. Example: MOV AX, [BX+SI] uses based indexed addressing.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Addressing Modes",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "addressing modes",
            "8086",
            "register",
            "indexed",
            "examples"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the purpose and types of registers in the 8086 microprocessor, and how they are used in instruction execution and data manipulation?",
        "answer": "8086 has general purpose (AX, BX, CX, DX), segment (CS, DS, SS, ES), pointer (SP, BP), and index (SI, DI) registers used for data, addressing, and control.",
        "year": 2024,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Microprocessor Architecture",
        "subtopic": "Register Set",
        "type": "theory",
        "marks": 10,
        "difficulty": "easy",
        "keywords": [
            "8086",
            "registers",
            "general purpose",
            "segment",
            "pointer"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What are addressing modes in computer architecture, and why are they important for effective programming? Provide explanations for different addressing modes commonly used in microprocessors. For each addressing mode, give a detailed example of how it is used in an assembly language instruction for the 8086 microprocessor, along with the corresponding memory or register addresses.",
        "answer": "Addressing modes define how operands are accessed. Modes include register, immediate, direct, indirect, indexed. Example: MOV AX, [2000H] uses direct addressing.",
        "year": 2024,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Addressing Modes",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "addressing modes",
            "8086",
            "effective programming",
            "memory",
            "register"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the following instructions with suitable examples. 1. MOV, 2. MOVSB, 3. CMP, 4. ROR, 5. RCR, 6. ROL, 7. RCL, 8. JGE, 9. JC, 10. LODSB",
        "answer": "MOV transfers data, MOVSB moves byte, CMP compares, ROR/RCR rotate right, ROL/RCL rotate left, JGE jumps if greater/equal, JC jumps on carry, LODSB loads byte.",
        "year": 2024,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Instruction Types",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "MOV",
            "CMP",
            "rotate",
            "jump",
            "LODSB"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Write an assembly language program for the 8086 microprocessor to find the maximum value among a set of 8-bit unsigned integers stored in memory at five consecutive addresses starting from 2000:3000.",
        "answer": "Use a loop to compare each element with the current maximum, update if larger, and store the final maximum in a register or memory.",
        "year": 2024,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Finding Maximum",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "maximum",
            "unsigned",
            "loop"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain about all the four control transfer addressing modes with suitable examples.",
        "answer": "Intrasegment direct (near jump), intrasegment indirect, intersegment direct (far jump), intersegment indirect. Example: JMP 0200H (near), JMP FAR PTR label (far).",
        "year": 2024,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Control Transfer Addressing",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "control transfer",
            "addressing modes",
            "jump",
            "8086",
            "intrasegment"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Write a program for 8086 microprocessor to check whether the data coming from the port having address 7789h is same as the value in AL register. If both the values are same, send the value 0000h to the port having address 34EFh. If both the values are not same, send the value FFFFh to the same above port.",
        "answer": "Use IN to read port 7789H, CMP to compare with AL, conditional jump to send 0000H or FFFFH to port 34EFH using OUT instruction.",
        "year": 2024,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "I/O Operations",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "port",
            "I/O",
            "CMP",
            "conditional"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "The 8086 microprocessor executes the following program. Find out the values of all the flags at the end of the program execution. Also, show the values of the registers after each instruction execution. MOV AX,3C49H; MOV BX, 2F18H; ADD AX, BX; MUL BL; SUB AX, BX; DIV BH; ADD AX, BX",
        "answer": "Track register and flag changes after each instruction: MOV loads values, ADD sets CF/OF if overflow, MUL updates AX/DX, SUB/DIV modify flags accordingly.",
        "year": 2024,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Flag Register Updates",
        "type": "numerical",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "8086",
            "flags",
            "register",
            "ADD",
            "MUL",
            "DIV"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Explain about stack of 8086. With suitable examples and diagrams, explain the PUSH and POP instructions?",
        "answer": "Stack is a LIFO structure using SS:SP. PUSH decrements SP and stores data; POP retrieves data and increments SP. Example: PUSH AX, POP BX.",
        "year": 2024,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Memory Organization",
        "subtopic": "Stack Operations",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "stack",
            "PUSH",
            "POP",
            "SP"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Draw the flowchart of the non-restoring algorithm and perform the calculations for 45/7. Discuss each step in detail.",
        "answer": "Non-restoring division uses repeated subtraction and shift. For 45/7: quotient = 6, remainder = 3. Steps involve shift, subtract, check sign, adjust.",
        "year": 2025,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "non-restoring",
            "division",
            "algorithm",
            "flowchart",
            "45/7"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "The contents of the following registers are: a) CS: 4232 H b) DS: 6335 H c) SS: 2526 H d) IP:1232 H e) SP:3422 H f) DI:6320 H, g) AX:5874 H, h) BX:7481H. Calculate the corresponding effective physical addresses for the provided segment and offset addresses: i) CS ii) DS iii) SS iv) MOV AX, 5000 [BX] v) MOV 5000[BX] [DI], AX",
        "answer": "Physical address = segment × 10H + offset. CS: 42320H+1232H=43552H; DS: 63350H+offset; SS: 25260H+offset; MOV calculations follow segment:offset formula.",
        "year": 2025,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Microprocessor Architecture",
        "subtopic": "Physical Address Calculation",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "physical address",
            "segment",
            "offset",
            "registers"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Write an assembly language program in 8086 to search the largest data in the array. Consider the data array as: 7654H, 2365H, 9802H, 1234H, 5982H, 0416H",
        "answer": "Initialize largest with first element, loop through array, compare each element, update largest if greater, store result in register or memory.",
        "year": 2025,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Finding Maximum",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "largest",
            "array",
            "search"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the execution cycle of each of the following instructions in terms of micro-operations and their associated control signals: ADD AX, [2340H]",
        "answer": "Fetch: MAR←PC, MBR←Memory, PC←PC+1. Decode: IR←MBR. Execute: MAR←IR(Address), MBR←Memory, AX←AX+MBR. Control signals: C2, C5, CR, C8.",
        "year": 2025,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 4",
        "covered_modules": [
            "Module 4"
        ],
        "syllabus_scope": "partial",
        "topic": "Control Unit",
        "subtopic": "Micro-operations",
        "type": "theory",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "micro-operations",
            "control signals",
            "ADD",
            "execution cycle",
            "8086"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Assuming a unique control signal for each micro-operation, design a control circuitry for the instructions using minimum logic gates",
        "answer": "Use decoders to generate control signals from instruction opcode and timing states. Combine with AND/OR gates to activate specific micro-operations per instruction.",
        "year": 2025,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 4",
        "covered_modules": [
            "Module 4"
        ],
        "syllabus_scope": "partial",
        "topic": "Control Unit",
        "subtopic": "Hardwired Control",
        "type": "theory",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "control signals",
            "logic gates",
            "hardwired",
            "decoder",
            "micro-operations"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Explain the basic elements of a processor? Describe the micro-operations that the processor performs. And also determine the functions that the control unit must perform to cause the micro-operations to be performed.",
        "answer": "Basic elements: ALU, registers, control unit. Micro-operations: fetch, decode, execute. Control unit generates timing and control signals for each micro-operation.",
        "year": 2025,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 4",
        "covered_modules": [
            "Module 4"
        ],
        "syllabus_scope": "partial",
        "topic": "Control Unit",
        "subtopic": "Processor Organization",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "processor",
            "micro-operations",
            "control unit",
            "ALU",
            "registers"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Demonstrate the multiplication approach using Booth's algorithm to multiply 09 by 08.",
        "answer": "Booth's algorithm uses add-subtract-shift based on multiplier bit pairs. For 9×8: result = 72 (01001000 in binary).",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 2",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "Booth Algorithm",
        "type": "numerical",
        "marks": 12,
        "difficulty": "medium",
        "keywords": [
            "Booth",
            "multiplication",
            "algorithm",
            "09",
            "08"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What is the micro-operation required for following instruction? (a) STC (b) MOV [R1], R2 (c) ADD R1, [BX]",
        "answer": "STC: Set carry flag CF←1. MOV [R1],R2: MAR←R1, MBR←R2, Memory←MBR. ADD R1,[BX]: MAR←BX, MBR←Memory, R1←R1+MBR.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Micro-operations",
        "type": "theory",
        "marks": 12,
        "difficulty": "medium",
        "keywords": [
            "micro-operation",
            "STC",
            "MOV",
            "ADD",
            "control"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Referring to the figures below, (a) Depict the control signals required for the fetch and execution cycle of ADD 200. (b) Express the Boolean expression for each of the control signals. (c) Implement the Boolean expressions for each of the control signals using a minimum number of gates.",
        "answer": "Fetch: MAR←PC, IR←Memory, PC←PC+1. Execute: MAR←IR(Address), AC←AC+MBR. Control signals: C2, C5, C8, C11. Boolean: C2=T0, C5=T1, etc. Implement with AND/OR gates.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Hardwired Control",
        "type": "derivation",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "control signals",
            "Boolean",
            "fetch",
            "execution",
            "gates"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "An 8-way set-associative cache memory unit with a capacity of 16 KB is built using a block size of 8 words. The word length is 24 bits. The size of the physical address space is 4 GB. Calculate the number of bits required for the SET field and TAG field.",
        "answer": "Block size=8 words, 16KB cache, 8-way set. Blocks=16KB/(8×3B)=682≈128 sets (approx). Set bits=log2(128)=7, tag=32-7-5=20 bits.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 5",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Memory Organization",
        "subtopic": "Cache Mapping",
        "type": "numerical",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "cache",
            "set-associative",
            "TAG",
            "SET",
            "address"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "A four-stage pipeline has stage delays as 150, 120, 160 and 140 ns respectively. Registers are used between the stages and have a delay of 5 ns each. Assuming constant clocking rate, the total time taken to execute 1000 instructions on the pipeline will be?",
        "answer": "Max stage delay=160ns, register delay=5ns, clock period=165ns. Total time = (4+1000-1)×165ns = 165.495μs.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 6",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Pipelining",
        "subtopic": "Pipeline Timing",
        "type": "numerical",
        "marks": 12,
        "difficulty": "medium",
        "keywords": [
            "pipeline",
            "stage delay",
            "clock period",
            "execution time",
            "1000 instructions"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Compute the product -5 × -7 using 4-bit twos complement notation based on Booth's algorithm?",
        "answer": "Convert -5 (1011) and -7 (1001) to 2's complement. Apply Booth's algorithm: result = 35 (00100011 in 8-bit).",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 2",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "Booth Algorithm",
        "type": "numerical",
        "marks": 12,
        "difficulty": "medium",
        "keywords": [
            "Booth",
            "twos complement",
            "multiplication",
            "-5",
            "-7"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the concept of interrupts and the role of the Interrupt Vector Table (IVT) in managing interrupts in the context of 8086 microprocessor architecture. Provide examples of non-maskable and maskable interrupts?",
        "answer": "Interrupts signal CPU to handle events. IVT stores ISR addresses. Non-maskable: NMI (hardware failure). Maskable: INTR (keyboard, timer).",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 3",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Interrupt Handling",
        "subtopic": "Interrupt Vector Table",
        "type": "theory",
        "marks": 12,
        "difficulty": "medium",
        "keywords": [
            "interrupt",
            "IVT",
            "8086",
            "maskable",
            "non-maskable"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "A 5-stage pipelined processor has the stages: Instruction Fetch (IF), Instruction Decode (ID), Operand Fetch (OF), Execute (EX) and Write Operand (WO). The IF, ID, OF, and WO stages take 1 clock cycle each for any instruction. The execution stage takes 1 clock cycle for ADD and SUB instructions, 3 clock cycles for MUL instruction, and 6 clock cycles for DIV instruction. a. How many clock cycles are required to execute the following sequence of instructions with pipelining? Prepare the pipeline diagram. MUL R2, R10, R1; DIV R5, R3, R4; ADD R2, R5, R2; SUB R5, R2, R6 b. If the Microcontroller frequency is 2MHz, what is the operating frequency? Also calculate the number of clock cycles without pipelining.",
        "answer": "a) Pipeline stages overlap. MUL takes 7 cycles, DIV 10, ADD/SUB 5 each. Total with hazards ≈ 15-20 cycles. b) Operating freq = 2MHz/max_stage_delay. Without pipeline: sum of all instruction cycles.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 6",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Pipelining",
        "subtopic": "Pipeline Diagram",
        "type": "numerical",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "pipeline",
            "5-stage",
            "clock cycles",
            "MUL",
            "DIV",
            "frequency"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "A processor has 64 GB of RAM and 2MB of cache memory. If the size of the cache block is 128 bytes, then explain the mapping structure using 32-way associative mapping with a suitable diagram. Besides, find the following parameters a. Number of searches b. Number of blocks in a set c. Number of blocks in the RAM d. Number of sets in the RAM e. Tag size f. Memory address structure",
        "answer": "32-way set-associative: 32 blocks/set. Blocks in cache = 2MB/128B = 16K. Sets = 16K/32 = 512. RAM blocks = 64GB/128B. Tag = address_bits - set_bits - offset_bits. Searches = 32 comparisons per access.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 5",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Memory Organization",
        "subtopic": "Cache Mapping",
        "type": "numerical",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "cache",
            "32-way associative",
            "tag",
            "RAM",
            "block size"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Design a microcontroller instruction pipeline to execute a program which has 6 instructions. Each instruction has 4 pipeline stages in the following order – Instruction Fetch (IF), Instruction Decode (ID), Execute (Ex), and Register Write Back (WB). The fetch operation takes 1 clock cycle, decode operation takes 1 clock cycles, and register write back takes 2 cycles. The execution operation takes various clock cycles in each instruction whose values are (in the order of each instruction) 2, 5, 7, 6, 4, 2 clock cycles. a. With necessary diagrams, calculate the total number of clock cycles that will take to execute the program using pipeline. If the microcontroller is given a clock with input clock frequency 1.5 GHz, what is the maximum clock frequency with which the microcontroller can operate? b. If the instruction pipeline is flushed after every 2 instructions, calculate the total number of clock cycles taken.",
        "answer": "a) Pipeline diagram shows overlapping stages. Total cycles = 4 + max(execute_times) + 2 ≈ 20-25 cycles. Max freq = 1.5GHz/longest_stage. b) Flushing adds stall cycles, total increases significantly.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 6",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Pipelining",
        "subtopic": "Pipeline Performance",
        "type": "numerical",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "pipeline",
            "clock cycles",
            "flush",
            "microcontroller",
            "frequency"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Convert the following decimal number into 64-bit IEEE 754 format 62597.57719781 x 2^-11. Also convert the given binary number into decimal 1 10010101011 10101111011100000000.",
        "answer": "IEEE 754: sign=0, exponent=biased, mantissa=normalized fraction. Binary to decimal: convert exponent and mantissa to base 10 using IEEE 754 format.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 1",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Data Representation",
        "subtopic": "IEEE 754 Format",
        "type": "numerical",
        "marks": 12,
        "difficulty": "medium",
        "keywords": [
            "IEEE 754",
            "64-bit",
            "floating point",
            "conversion",
            "binary"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "For a processor requiring 60 micro-operations for all the instructions, show how this will be implemented using Wilke's design with suitable diagrams. Show how the control signals are generated of any two instructions of your choosing.",
        "answer": "Wilke's design uses horizontal microprogramming with control memory. Each micro-operation has a dedicated control signal. Example: Fetch and Execute generate specific control signals via microinstruction sequencing.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Microprogrammed Control",
        "type": "theory",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "Wilke",
            "microprogrammed",
            "control signals",
            "micro-operations",
            "design"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Design the memory mapping between the Cache memory of 16KB to the main memory of 512KB using a 2-way set associative method where the block size is of 2KB. Consider each memory location is byte addressable. Assume the cache is having the below given values from the respective sets of main memory. For example, 'S61 B3' represents Block 3 from Set 61 of the main memory. Now, let the CPU is trying to access the memory location 5612. Determine whether you will have a cache HIT or a MISS?",
        "answer": "2-way set-associative: 16KB cache, 2KB blocks → 8 blocks, 4 sets. Address 5612: extract set and tag bits, compare with cache contents. If tag matches, HIT; else MISS.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 5",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Memory Organization",
        "subtopic": "Cache Hit/Miss",
        "type": "numerical",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "cache",
            "2-way associative",
            "HIT",
            "MISS",
            "memory mapping"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain how the 3-stage and 4-stage pipelined microprocessors work with the help of diagrams and derive the expressions for finding the time required for executing 'n' instructions? Identify the type of hazard that can result, if the following instructions are executed on a pipelined microprocessor and how they can be avoided? SUB [5000H], AL; MOV BL, [5000H]",
        "answer": "3-stage: Fetch, Decode, Execute. 4-stage: adds Write-back. Time = (stages + n - 1) × clock_period. Hazard: Data hazard (RAW). Avoid using forwarding or stalling.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 6",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Pipelining",
        "subtopic": "Hazards",
        "type": "theory",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "pipeline",
            "hazards",
            "data hazard",
            "forwarding",
            "stalling"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "How to represent the signed integer numbers? Perform arithmetic addition and subtraction operation of 31 and 12 using two's complement. In this example, explain how to handle the overflow?",
        "answer": "2's complement: 31 (00011111), 12 (00001100). Add: 31+12=43. Subtract: 31-12=19. Overflow occurs if sign bits differ incorrectly; check MSB for overflow detection.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 1",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Data Representation",
        "subtopic": "Twos Complement",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "twos complement",
            "signed",
            "overflow",
            "addition",
            "subtraction"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Demonstrate and explain how control signals are generated using Micro-Programmed control unit.",
        "answer": "Microprogrammed control uses control memory storing microinstructions. Control signals are generated by sequencing through microinstructions based on opcode and condition flags.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Microprogrammed Control",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "microprogrammed",
            "control signals",
            "control memory",
            "microinstructions",
            "sequencing"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What are the different phases of a basic computer instruction cycle? Explain instruction cycle with flowchart.",
        "answer": "Phases: Fetch, Decode, Execute, Write-back. Fetch gets instruction, Decode interprets it, Execute performs operation, Write-back stores result. Flowchart shows cyclic process.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Instruction Cycle",
        "type": "theory",
        "marks": 10,
        "difficulty": "easy",
        "keywords": [
            "instruction cycle",
            "fetch",
            "decode",
            "execute",
            "flowchart"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain a function of the memory management unit in a typical computer. Demonstrate Direct and Set associative map technique in cache memory.",
        "answer": "MMU translates virtual to physical addresses. Direct mapping: block maps to specific cache line. Set-associative: block maps to any line within a set, offering flexibility.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 5",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Memory Organization",
        "subtopic": "Cache Mapping",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "MMU",
            "cache",
            "direct mapping",
            "set-associative",
            "memory"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What is instruction pipelining? Discuss the conflicts that occurred during instruction Pipelining?",
        "answer": "Instruction pipelining overlaps fetch, decode, execute stages. Conflicts: structural (resource), data (RAW, WAR, WAW), control (branch) hazards affect pipeline efficiency.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 6",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Pipelining",
        "subtopic": "Hazards",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "pipelining",
            "hazards",
            "structural",
            "data",
            "control"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "How floating-point addition is implemented. Consider the floating-point number X = 10.25, Y = -17.70. Compute X+Y and write its equivalent in IEEE 32 bit format",
        "answer": "Align exponents, add mantissas, normalize result. X=10.25, Y=-17.70 → X+Y=-7.45. Convert to IEEE 754: sign=1, exponent=biased, mantissa=normalized fraction.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 1",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "Floating Point Addition",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "floating point",
            "IEEE 754",
            "addition",
            "normalization",
            "mantissa"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Consider x = 1.0001 x 2^6, y = 0.111010 x 2^4. Represent x, y in IEEE 32 bit format. Compute (x + y) and write its equivalent in IEEE format.",
        "answer": "Normalize x and y, convert to IEEE 754. Align exponents, add mantissas, normalize result, adjust exponent and mantissa, represent in IEEE 32-bit format.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 1",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "Floating Point Addition",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IEEE 754",
            "floating point",
            "addition",
            "normalization",
            "exponent"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Discuss the required hardware, algorithm for Booth's Multiplication Algorithm. Compute the multiplication result of x and y using Booth's algorithm. Where x = 12 and y = 08",
        "answer": "Hardware: registers for multiplicand, multiplier, accumulator. Algorithm: add-subtract-shift based on bit pairs. 12×8=96 using Booth's steps.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 2",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "Booth Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "Booth",
            "multiplication",
            "hardware",
            "algorithm",
            "12x8"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Demonstrate the division approach using restoring algorithm to divide 30 by 5.",
        "answer": "Restoring division: shift, subtract, restore if negative, repeat. 30÷5: quotient=6, remainder=0. Steps involve shift-subtract-check-restore cycle.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 2",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "restoring",
            "division",
            "algorithm",
            "30/5",
            "quotient"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Write an assembly language program to calculate the result of the logical expression X = (A⊕B) + AB̄ using 8086 microprocessors. the numbers A and B are 16-bit number stored at memory location 3000 and 3001 and store result into 6000 memory address.",
        "answer": "Load A and B, XOR for A⊕B, NOT B, AND for AB̄, ADD results, store at 6000H using MOV, XOR, NOT, AND, ADD instructions.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 3",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Assembly Programming",
        "subtopic": "Logical Operations",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "logical expression",
            "XOR",
            "AND"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Clarify the importance of various memory units in a typical computer system. Demonstrate the set associative mapping technique in cache memory.",
        "answer": "Memory hierarchy: registers (fast), cache (medium), RAM (large), disk (slow). Set-associative cache: blocks map to sets, offering balance between direct and fully associative mapping.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 5",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Memory Organization",
        "subtopic": "Cache Mapping",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "memory hierarchy",
            "cache",
            "set-associative",
            "mapping",
            "RAM"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Demonstrate the hardware implementation for multiply 53 with -23 Using array multiplication method.",
        "answer": "Array multiplier uses partial products and parallel adders. Convert -23 to 2's complement, generate partial products, sum using carry-save adders, result = 53×(-23) = -1219.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 2",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "Array Multiplication",
        "type": "numerical",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "array multiplication",
            "hardware",
            "partial products",
            "53",
            "-23"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Demonstrate the I/O interface with block diagram and also show how data transfers can be controlled using handshaking techniques?",
        "answer": "I/O interface connects peripherals to CPU using data, address, control buses. Handshaking uses ready/acknowledge signals to synchronize data transfer between CPU and I/O devices.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 3",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "I/O Organization",
        "subtopic": "Handshaking",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "I/O interface",
            "handshaking",
            "data transfer",
            "ready",
            "acknowledge"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "(a) Discuss instruction pipelining and various hazards that occurred during instruction Pipelining. (b) Differentiate between RISC & CISC based microprocessors.",
        "answer": "a) Pipelining overlaps instruction stages. Hazards: structural, data, control. b) RISC: simple instructions, fixed format. CISC: complex instructions, variable format, more addressing modes.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 6",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Pipelining",
        "subtopic": "RISC vs CISC",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "pipelining",
            "hazards",
            "RISC",
            "CISC",
            "microprocessors"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "How to represent the signed integer numbers? Perform arithmetic operation in binary using 1's and 2's complement representation (i). (+42) + (-13) (ii). (-34) – (-15)",
        "answer": "1's complement: invert bits. 2's complement: invert+1. (i) 42+(-13)=29. (ii) -34-(-15)=-19. Use 2's complement for subtraction, check overflow.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 1",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Data Representation",
        "subtopic": "Complement Arithmetic",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "1s complement",
            "2s complement",
            "signed",
            "arithmetic",
            "binary"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Demonstrate and explain how control signals are generated using hardwired control.",
        "answer": "Hardwired control uses combinational logic (decoders, gates) to generate control signals from instruction opcode and timing states. Fast but inflexible compared to microprogrammed control.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Hardwired Control",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "hardwired control",
            "control signals",
            "decoder",
            "logic gates",
            "opcode"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Discuss about control memory? In the following figure of microprogrammed control unit, find out the control signals of the first five micro Instructions of an instruction. The first microInstruction address is 110 provided by IR register. The F1 and F2 are flag bits.",
        "answer": "Control memory stores microinstructions. Sequencing uses IR and flags. First five microinstructions decode opcode, fetch operands, execute, set flags, branch based on F1/F2.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Microprogrammed Control",
        "type": "theory",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "control memory",
            "microprogrammed",
            "microinstructions",
            "flags",
            "IR"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Assume an Intel processor has following memory configuration: Size of main memory 8 GB, Size of cache memory 8 KB, Size of a cache block 64 Bytes. A cache mapping technique is used which provides exactly 4 searches to find a hit or miss. Explain the mapping technique using diagram. Find out the Tag size, number of searches, number of blocks in a set, number of sets in main memory, memory address structure and method of searching required for the mapping.",
        "answer": "4-way set-associative: 4 blocks/set. Cache blocks=8KB/64B=128. Sets=128/4=32. RAM blocks=8GB/64B. Tag=address_bits-5(set)-6(offset). Searches=4 comparisons per access.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 5",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Memory Organization",
        "subtopic": "Cache Mapping",
        "type": "numerical",
        "marks": 15,
        "difficulty": "hard",
        "keywords": [
            "4-way associative",
            "cache",
            "tag size",
            "memory mapping",
            "8GB"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Discuss about spatial and temporal parallelism in a super-scalar pipeline architecture. Discuss the control hazard using w.r.t following example and indicate the instructions whose results may need to be flushed out from a 5 stages pipeline processor: MOV AH, 20H; DEC AH; JZ Lable1; MOV [60F0H], AH; ADD CL, DH; DEC [60A3H]; SUB DH, [60A3H]; Lable1: XOR AH, DH; MOV[2002H],AH",
        "answer": "Spatial: multiple functional units. Temporal: pipeline stages. Control hazard at JZ: flush MOV, ADD if branch taken. Use branch prediction to minimize flushing.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 6",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Pipelining",
        "subtopic": "Hazards",
        "type": "theory",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "superscalar",
            "parallelism",
            "control hazard",
            "flush",
            "pipeline"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Convert the following 32-bit binary number to its decimal floating-point equivalent: Sign Exponent Mantissa 1 10100010 11010000…..0",
        "answer": "Sign=1 (negative). Exponent=10100010 (162 bias 127 = 35). Mantissa=1.11010000. Value = -1 × 2^35 × 1.8125 ≈ -6.2×10^10.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 1",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Data Representation",
        "subtopic": "IEEE 754 Conversion",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IEEE 754",
            "binary to decimal",
            "floating point",
            "exponent",
            "mantissa"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Demonstrate the hardware implementation and algorithm for multiply operation",
        "answer": "Hardware: multiplicand, multiplier registers, adder, accumulator. Algorithm: shift-and-add or Booth's. Partial products added, result in accumulator.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 2",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "Multiplication Hardware",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "multiplication",
            "hardware",
            "algorithm",
            "shift-add",
            "accumulator"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "(a) What is the I/O interface? show how I/O devices can be interfaced with a block diagram (b) How data transfers can be controlled using handshaking techniques?",
        "answer": "a) I/O interface connects peripherals using data/address/control buses. Block diagram shows CPU, I/O ports, devices. b) Handshaking uses ready/acknowledge signals for synchronized transfer.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 3",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "I/O Organization",
        "subtopic": "Handshaking",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "I/O interface",
            "handshaking",
            "block diagram",
            "data transfer",
            "peripherals"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What is instruction pipelining? Discuss the conflicts that occurred during instruction Pipelining?",
        "answer": "Pipelining overlaps instruction stages for parallelism. Conflicts: structural (resource), data (RAW/WAR/WAW), control (branch) hazards reduce efficiency.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 6",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Pipelining",
        "subtopic": "Hazards",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "pipelining",
            "conflicts",
            "hazards",
            "structural",
            "data"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the operation of CALL and RET instructions in the 8086 microprocessor. Describe how these instructions modify the Stack Pointer (SP) and Instruction Pointer (IP) during subroutine execution.",
        "answer": "CALL pushes IP (and CS for far call) onto stack, decrements SP, and jumps to subroutine. RET pops IP from stack, increments SP, and returns to caller.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Subroutine Instructions",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "CALL",
            "RET",
            "stack pointer",
            "IP",
            "subroutine"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "A CPU executes the instruction SUB AL, [2000H], which subtracts the contents of memory location 2000H from the register AL. Explain the fetch cycle and execute cycle of this instruction using appropriate micro-operations. If the CPU operates at 600 MHz and each micro-operation requires one clock cycle, determine the total time (in nanoseconds) required by the processor to complete the instruction (including both fetch and execute cycles).",
        "answer": "Fetch: MAR←PC, MBR←Memory, IR←MBR, PC←PC+1 (4 cycles). Execute: MAR←2000H, MBR←Memory, AL←AL-MBR (3 cycles). Total=7 cycles. Time=7×(1/600MHz)=11.67 ns.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3",
            "Module 4"
        ],
        "syllabus_scope": "partial",
        "topic": "Control Unit",
        "subtopic": "Micro-operations",
        "type": "numerical",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "SUB",
            "micro-operations",
            "fetch cycle",
            "execute cycle",
            "600 MHz"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "In a battery monitoring system, two 8-bit values representing voltage measurements from two cells are stored at 3000H and 3001H. Write an 8086 assembly language program that can do the following tasks: a. To add the two voltage values. b. Store the result in memory location 3002H. c. If the result is greater than 80H, store 01H at 3003H indicating high voltage, otherwise store 10H at 3003H. Implement the decision using an appropriate conditional jump instruction and unconditional jump instruction.",
        "answer": "MOV AL,[3000H]; ADD AL,[3001H]; MOV [3002H],AL; CMP AL,80H; JA HIGH; MOV BYTE PTR[3003H],10H; JMP DONE; HIGH: MOV BYTE PTR[3003H],01H; DONE: HLT",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Conditional Operations",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "conditional jump",
            "CMP",
            "JA"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the different flags present in the 8086 Flag Register and their roles in arithmetic and logical operations.",
        "answer": "Status flags: CF (carry), PF (parity), AF (auxiliary carry), ZF (zero), SF (sign), OF (overflow). Control flags: DF (direction), IF (interrupt), TF (trap). Each set based on result of operation.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Microprocessor Architecture",
        "subtopic": "Flag Register",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "flag register",
            "CF",
            "ZF",
            "SF",
            "OF"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Using the Non-Restoring Division Algorithm, perform the division of 9 base 10 by 3 base 10. Show the contents of registers A, Q, and M at each step of the algorithm. Finally determine the quotient and remainder obtained from the operation.",
        "answer": "M=0011, Q=1001. Initialize A=0000. Apply non-restoring: shift left AQ, subtract/add M based on sign of A, set Q bit. Quotient=3, Remainder=0 after 4 steps.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "non-restoring",
            "division",
            "9/3",
            "register A Q M",
            "algorithm"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Discuss the organization of an IAS (Institute for Advanced Study) computer and explain its architecture in detail. Describe the functions of the following registers in the Central Processing Unit (CPU) of IAS computer: a) Memory Buffer Register (MBR) b) Memory Address Register (MAR) c) Instruction Register (IR) d) Instruction Buffer Register (IBR) e) Program Counter (PC) f) Accumulator (AC), and, Multiplier-Quotient Register (MQ)",
        "answer": "IAS: 40-bit word memory. MBR: holds data to/from memory. MAR: holds address for memory access. IR: holds current opcode. IBR: holds right instruction. PC: next instruction address. AC: main computation register. MQ: holds multiplier/quotient.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "IAS Computer",
        "subtopic": "IAS Architecture",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IAS",
            "MBR",
            "MAR",
            "IR",
            "IBR",
            "PC",
            "AC",
            "MQ"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Perform addition and subtraction operation with 5 bit signed magnitude for following: a. -8 & -6  b. 12 & -3",
        "answer": "a) -8 = 11000, -6 = 10110. Addition: magnitudes 8+6=14, result=-14=11110. Subtraction: 8-6=2, result=-2=10010. b) 12=01100, -3=10011. Addition: 12-3=9=01001. Subtraction: 12+3=15=01111.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Data Representation",
        "subtopic": "Sign Magnitude Arithmetic",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "sign magnitude",
            "5-bit",
            "addition",
            "subtraction",
            "signed"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "A program has 150 trillion instructions. Assume that there are 50% ALU instructions, 10% load/store instructions, 10% branch instructions, 10% string instructions, 20% I/O instructions. The cycles required to execute these instructions are 3, 2, 1, 5, 4, respectively. Each cycle is 15 μ sec each. Compute the MIPS rate and total execution time.",
        "answer": "Avg CPI = 0.5×3+0.1×2+0.1×1+0.1×5+0.2×4 = 1.5+0.2+0.1+0.5+0.8 = 3.1. Total cycles = 150T×3.1. Time = total_cycles × 15μs. MIPS = 1/(CPI×cycle_time×10^6).",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Computer Performance",
        "subtopic": "MIPS and CPI",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "MIPS",
            "CPI",
            "execution time",
            "instruction mix",
            "150 trillion"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Convert 21.625 and -31.375 in Single-Precision format. Show all steps.",
        "answer": "21.625=10101.101, normalized=1.0101101×2^4. IEEE: 0|10000011|01011010000...0. -31.375=11111.011, normalized=1.1111011×2^4. IEEE: 1|10000011|11110110000...0.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Data Representation",
        "subtopic": "IEEE 754 Format",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IEEE 754",
            "single precision",
            "21.625",
            "-31.375",
            "floating point"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Provide a detailed flowchart illustrating Booth's algorithm for signed integer multiplication. Afterwards, apply Booth's algorithm to compute the product of -7 and 6. Show each step of the algorithm and the result.",
        "answer": "Booth's flowchart: init A=0,Q-1=0. Check Q0,Q-1: 10→A=A-M, 01→A=A+M, else no-op, then ASR. -7×6=-42. Apply 4-bit steps: -7=1001, 6=0110. Steps show add/subtract and shifts.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Booth Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "Booth",
            "multiplication",
            "-7 x 6",
            "flowchart",
            "signed"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Describe the basic functional units of a computer system with a detailed explanation of each.",
        "answer": "Five functional units: Input (receives data), Memory (stores data/instructions), ALU (performs arithmetic/logic), Control Unit (sequences operations), Output (presents results). Connected via system bus.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Computer Organization",
        "subtopic": "Computer Components",
        "type": "theory",
        "marks": 10,
        "difficulty": "easy",
        "keywords": [
            "functional units",
            "ALU",
            "control unit",
            "memory",
            "input output"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain in detail about CISC and RISC machines. Also, differentiate between CISC and RISC architectures.",
        "answer": "CISC: complex variable-length instructions, many addressing modes, microprogrammed control. RISC: simple fixed-length instructions, load/store architecture, hardwired control, more registers, pipelining-friendly.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Computer Organization",
        "subtopic": "RISC vs CISC",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "CISC",
            "RISC",
            "differentiate",
            "architecture",
            "instructions"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "a) Express the decimal value -12 in IEEE-754 32-bit floating-point format and write the result in hexadecimal form. b) Given the IEEE-754 single-precision floating-point representation with bias 127 as S=1, E=10000001, F=11110000000000000000000, determine the corresponding decimal value (rounded to two decimal places).",
        "answer": "a) -12=1100, normalized=1.1×2^3. IEEE: 1|10000010|10000000...0 = C1400000H. b) Sign=-1, E=129-127=2, value=-1×1.111×2^2=-7.75.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Data Representation",
        "subtopic": "IEEE 754 Format",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IEEE 754",
            "-12",
            "hexadecimal",
            "floating point",
            "32-bit"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "A benchmark program is run on a 40 MHz processor. The executed program consists of 100,000 instruction executions, with the following instruction mix and clock cycle counts: Integer arithmetic: 45,000 instructions, CPI=1; Data transfer: 32,000 instructions, CPI=2; Floating point: 15,000 instructions, CPI=2; Control transfer: 8,000 instructions, CPI=2. Determine the following: a) Effective CPI b) MIPS rate c) Execution time for this program.",
        "answer": "Total cycles=45000×1+32000×2+15000×2+8000×2=45000+64000+30000+16000=155000. Effective CPI=155000/100000=1.55. Time=155000/40MHz=3.875ms. MIPS=40MHz/1.55=25.8.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Computer Performance",
        "subtopic": "MIPS and CPI",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "CPI",
            "MIPS",
            "execution time",
            "40MHz",
            "benchmark"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Multiply (+7) × (-3) using Booth's algorithm. Show all steps clearly.",
        "answer": "+7=0111, -3=1101 in 4-bit. Apply Booth's: A=0000, Q=1101, Q-1=0. Steps: check Q0,Q-1 pairs, add/subtract M=0111, ASR each step. Result=-21=11101011.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Booth Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "Booth",
            "multiplication",
            "+7 x -3",
            "4-bit",
            "algorithm"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Name and describe the main functional units of a computer and explain their roles in executing a program. How does computer architecture differ from computer organization? Give one example of each.",
        "answer": "Units: CPU (ALU + CU), Memory, I/O. Architecture: ISA visible to programmer (e.g., x86 instruction set). Organization: physical implementation (e.g., pipelining, cache placement).",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Computer Organization",
        "subtopic": "Architecture vs Organization",
        "type": "theory",
        "marks": 10,
        "difficulty": "easy",
        "keywords": [
            "functional units",
            "architecture",
            "organization",
            "ISA",
            "CPU"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "a. With suitable example explain the different methods of representing signed numbers. b. Using 2's complement method perform the following arithmetic (Consider 8 bit binary representation): i) -7+9 ii) -17-12",
        "answer": "Methods: Sign-magnitude, 1's complement, 2's complement. i) -7+9: 11111001+00001001=00000010=2. ii) -17-12: 11101111+11110100=11100011=-29.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Data Representation",
        "subtopic": "Complement Arithmetic",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "signed numbers",
            "2s complement",
            "-7+9",
            "-17-12",
            "8-bit"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "In an IAS architecture, describe how the MAR and MBR are involved in a fetch-execute cycle. With suitable example describe how does the interaction between these registers differ when the CPU is executing an instruction compared to reading or writing data?",
        "answer": "Fetch: MAR←PC, MBR←Memory[MAR] (read). Execute: MAR←operand address, MBR←Memory (read) or Memory←MBR (write). Instruction fetch always reads; execution may read or write memory.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "IAS Computer",
        "subtopic": "Instruction Execution",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "MAR",
            "MBR",
            "fetch-execute",
            "IAS",
            "memory access"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "a. Represent the -57.6875 in to IEEE 32-bit floating point representation. b. Find the decimal equivalent of the following binary number represented in IEEE 32 bit floating point representation: 0 10000101 10110100011100101000000",
        "answer": "a) -57.6875=111001.1011, normalized=1.110011011×2^5. IEEE: 1|10000100|11001101100000...0. b) S=0, E=133-127=6, value=1.101101000111×2^6=110.110100...=54.78125.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Data Representation",
        "subtopic": "IEEE 754 Format",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IEEE 754",
            "-57.6875",
            "32-bit",
            "floating point",
            "conversion"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Using Booth's algorithm perform the multiplication of -6 x 5.",
        "answer": "-6=11010, 5=00101 in 4-bit (use 5-bit for safety). Apply Booth's steps: A=0, Q=-6, M=5. Check bit pairs, add/subtract M, ASR. Result=-30=11100010.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Booth Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "Booth",
            "multiplication",
            "-6 x 5",
            "signed",
            "algorithm"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Draw the block diagram of the IAS (Institute for Advanced Study) computer architecture. Explain the structure of the IAS machine, describe the functions of its major registers, and explain how the IAS instruction set is classified into left and right instructions.",
        "answer": "IAS block: Memory, MAR, MBR, IR, IBR, PC, AC, MQ, ALU, Control Unit. Each 40-bit word holds two 20-bit instructions (left and right). Left instruction fetched first, right buffered in IBR.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "IAS Computer",
        "subtopic": "IAS Architecture",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IAS",
            "block diagram",
            "left right instruction",
            "registers",
            "40-bit"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Define MIPS (Million Instructions Per Second). List the factors that affect the execution time of a program on a multicore processor. Analyze the performance requirements of an octa-core processor executing 40 billion instructions within 8 seconds. Given the instruction mix (15% with CPI=5, 25% with CPI=3, 35% with CPI=2, and 25% with CPI=1), compute the effective CPI and determine the minimum operating frequency per core.",
        "answer": "MIPS=f/CPI×10^-6. Effective CPI=0.15×5+0.25×3+0.35×2+0.25×1=0.75+0.75+0.70+0.25=2.45. Total instructions per core=5B. Freq=5B×2.45/8s=1.53GHz per core.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Computer Performance",
        "subtopic": "MIPS and CPI",
        "type": "numerical",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "MIPS",
            "octa-core",
            "CPI",
            "frequency",
            "multicore"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Convert the decimal value -13.15 into its IEEE 754 Single-precision (32-bit) floating-point representation. Show all intermediate steps, including determination of the sign bit, biased exponent, and mantissa.",
        "answer": "Sign=1. 13=1101, 0.15≈0.0010011... 13.15≈1101.0010011... Normalized=1.1010010011...×2^3. Biased exponent=3+127=130=10000010. Mantissa=10100100110011... Result: 1|10000010|10100100110011001100110.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Data Representation",
        "subtopic": "IEEE 754 Format",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IEEE 754",
            "-13.15",
            "single precision",
            "biased exponent",
            "mantissa"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Using sign-magnitude representation, perform the following operations on 8-bit signed numbers. Clearly indicate the sign bit, magnitude comparison, and result. (a) +42 + (-19) (b) -35 - (+21)",
        "answer": "a) +42=00101010, -19=10010011. Magnitudes differ, subtract: 42-19=23=00010111, positive result=00010111=+23. b) -35-21=-(35+21)=-56=10111000.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Data Representation",
        "subtopic": "Sign Magnitude Arithmetic",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "sign magnitude",
            "8-bit",
            "+42-19",
            "-35-21",
            "signed numbers"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain why Booth's algorithm is preferred over simple shift-and-add multiplication. Illustrate your answer by applying Booth's algorithm to multiply (-6) × (+5) using 4-bit signed representation.",
        "answer": "Booth's preferred because it handles signed numbers directly and reduces operations for strings of 1s. -6=1010, +5=0101 (4-bit). Apply Booth steps: result=-30=11100010.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Booth Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "Booth",
            "shift-and-add",
            "-6 x +5",
            "4-bit",
            "preferred"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Describe each binary step to perform the non-restoring division algorithm to divide (17) base 10 by (3) base 10 using.",
        "answer": "M=00011, Q=10001 (17). Initialize A=00000. Apply 5 non-restoring steps: shift AQ left, subtract/add M based on sign(A), set Q0. Quotient=5, Remainder=2.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "non-restoring",
            "division",
            "17/3",
            "binary steps",
            "algorithm"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Depict the architecture of 8086 microprocessor and explain each functional block.",
        "answer": "8086 architecture: BIU (bus interface unit) and EU (execution unit). BIU contains segment registers (CS,DS,SS,ES), IP, 6-byte prefetch queue, address adder. EU contains ALU, general registers, flags, and control.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Microprocessor Architecture",
        "subtopic": "8086 Block Diagram",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "architecture",
            "BIU",
            "EU",
            "functional blocks"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What is the role of segment registers and offset registers of 8086 microprocessors in physical memory location calculation? Describe in the context of 8086 microprocessor memory segmentation.",
        "answer": "Segment registers (CS, DS, SS, ES) hold base address. Physical address = Segment × 10H + Offset. Segmentation allows 1MB addressing with 16-bit registers. Overlap possible with 64KB segments.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Microprocessor Architecture",
        "subtopic": "Segment Registers",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "segment registers",
            "offset",
            "physical address",
            "8086",
            "memory segmentation"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Two integers, A and B are subtracted by 8086 execution unit ALU of 8086 processor as A-B. Identify the status of the 8086 flag register if A>B, A=B, and A<B. Assume suitable values of A and B to demonstrate the detailed process.",
        "answer": "A>B: CF=0, ZF=0, SF=0 (positive result). A=B: ZF=1, CF=0, SF=0 (zero result). A<B: CF=1, SF=1, ZF=0 (negative result). Use CMP instruction which performs A-B without storing result.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Flag Register Updates",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "SUB",
            "flags",
            "CF",
            "ZF",
            "comparison"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Write and discuss 8086 microprocessor assembly language code to find the average of 100 numbers.",
        "answer": "MOV SI,2000H; MOV CX,100; XOR DX,DX; XOR AX,AX; LOOP: ADD AX,[SI]; INC SI; INC SI; DEC CX; JNZ LOOP; MOV BX,100; DIV BX; MOV [3000H],AX.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Arithmetic Operations",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "average",
            "100 numbers",
            "DIV"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Perform the division of 13 ÷ 4 using the unsigned non-restoring division algorithm. Show each step of the division process clearly in a tabular format.",
        "answer": "M=0100, Q=1101 (13). A=0000. 4 steps: shift AQ left, subtract M if A≥0 else add M, set Q0=1 if A≥0 else 0. Quotient=3, Remainder=1.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "non-restoring",
            "division",
            "13/4",
            "tabular",
            "unsigned"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Describe the 8086 Flag Register, its importance, and explain the functions of CF, PF, AF, SF, and OF. Also differentiate between Control and Status flags.",
        "answer": "CF=carry, PF=parity, AF=auxiliary carry, SF=sign, OF=overflow. Status flags reflect arithmetic result. Control flags (DF, IF, TF) control CPU behavior. Status flags set automatically; control flags set by programmer.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Microprocessor Architecture",
        "subtopic": "Flag Register",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "flag register",
            "CF",
            "PF",
            "SF",
            "OF",
            "control flags"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "A data processing system stores 8 integer values in memory. The system must process only the odd numbers from the array to determine critical values used in further computation. You are required to design an 8086-assembly language solution that: a. Extracts the odd numbers from the array. b. Determines the maximum value among the extracted odd numbers. c. Stores the maximum odd value in a separate memory location. Note: Assume memory locations for input and output, wherever necessary.",
        "answer": "Load each value, TEST AL,01H to check odd (if ZF=0 it's odd), compare with current max, update max if greater, after loop store max at output memory location.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Finding Maximum",
        "type": "numerical",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "8086",
            "odd numbers",
            "maximum",
            "TEST",
            "assembly"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "A CPU has the following elements in its architecture: PC, MAR, IR, MBR, MAR [0000H-FFFFH], Buses, control unit, and Register A, B, C, D. Write the set of micro-operations for fetch and execute cycles with explanations for execution of the following instructions: a. SUB B, [2000H]  b. MOV [4000H], D",
        "answer": "a) Fetch: MAR←PC, MBR←Mem, IR←MBR, PC←PC+1. Execute: MAR←2000H, MBR←Mem[MAR], B←B-MBR. b) Fetch: same. Execute: MAR←4000H, MBR←D, Mem[MAR]←MBR.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 4",
        "covered_modules": [
            "Module 3",
            "Module 4"
        ],
        "syllabus_scope": "partial",
        "topic": "Control Unit",
        "subtopic": "Micro-operations",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "micro-operations",
            "SUB",
            "MOV",
            "fetch execute",
            "MAR MBR"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Describe the Interrupt Vector Table (IVT) in the Intel 8086. A device connected to the microprocessor generates interrupt type 46H. Using the Interrupt Vector Table shown below, determine the segment address and offset address of the Interrupt Service Routine (ISR) corresponding to this interrupt.",
        "answer": "IVT address for type 46H = 46H×4 = 118H. Read 4 bytes: [118H]=offset low, [119H]=offset high, [11AH]=segment low, [11BH]=segment high. Look up in provided table for actual values.",
        "year": 2026,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Interrupt Handling",
        "subtopic": "Interrupt Vector Table",
        "type": "numerical",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "IVT",
            "interrupt type 46H",
            "ISR",
            "segment",
            "offset"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Discuss the various components of a computer system with neat diagram.",
        "answer": "Components: CPU (ALU, control unit, registers), memory (RAM, ROM, cache), I/O devices, buses (data, address, control). Diagram shows interconnection via system bus.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Computer Organization",
        "subtopic": "Computer Components",
        "type": "theory",
        "marks": 10,
        "difficulty": "easy",
        "keywords": [
            "computer components",
            "CPU",
            "memory",
            "I/O",
            "bus"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What are Harvard and Von Neumann architectures? Which architecture is generally preferred among them?",
        "answer": "Von Neumann uses shared data/instruction memory and bus. Harvard uses separate buses and memories for data and instructions. Harvard preferred for speed; Von Neumann for simplicity and cost.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Computer Organization",
        "subtopic": "Von Neumann vs Harvard",
        "type": "theory",
        "marks": 10,
        "difficulty": "easy",
        "keywords": [
            "Von Neumann",
            "Harvard",
            "architecture",
            "shared memory",
            "bus"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "In the following assembly code written for the IAS computer, each word contains either a 40-bit constant or two 20-bit (left-L and right-R) instructions. The data contains three 100-word integer arrays, A(I), B(I) and C(I), starting at memory locations 101, 201 and 301, respectively. Examine the assembly code and determine what result it produces.",
        "answer": "The IAS program computes C(I) = A(I) + B(I) for 100 elements. It iterates using JUMP instructions, modifying memory addresses dynamically through STOR operations.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "IAS Computer",
        "subtopic": "IAS Assembly Programming",
        "type": "theory",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "IAS",
            "assembly",
            "array addition",
            "20-bit instruction",
            "40-bit word"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Using flowchart depict the procedure to perform -9 into 3 using Booth's Algorithm.",
        "answer": "Booth's: Convert -9 (1...0111) and 3 (011). Flowchart shows initialization, bit-pair examination, add/subtract multiplicand, arithmetic right shift, repeat. Result = -27.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Booth Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "Booth",
            "multiplication",
            "flowchart",
            "-9",
            "3"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Perform division of the following numbers using Restoring algorithm as Dividend = 17 and Divisor = 3.",
        "answer": "Restoring division: 17÷3. Quotient=5, Remainder=2. Steps: shift accumulator+dividend left, subtract divisor, if result negative restore and set Q bit=0, else Q bit=1.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "restoring",
            "division",
            "17/3",
            "quotient",
            "remainder"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Given that a program has 4 Million instructions with percentages of 40, 30, 30 for ALU related (Category I1), load/store (Category I2), and branching instructions (Category I3), respectively. Compare the performance of two personal computers (PC) using MIPS with processors configurations as follows: PC1: clock freq: 500 MHz; CPI I1: 2; CPI I2: 4; CPI I3: 4. PC2: clock freq: 700MHz; CPI I1: 1; CPI I2: 5; CPI I3: 5.",
        "answer": "PC1: Avg CPI=(0.4×2+0.3×4+0.3×4)=3.2. Time=4M×3.2/500MHz=25.6ms. PC2: Avg CPI=3.5. Time=4M×3.5/700MHz=20ms. PC2 is faster.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Computer Performance",
        "subtopic": "MIPS and CPI",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "MIPS",
            "CPI",
            "performance",
            "clock frequency",
            "instructions"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Represent 300.5625 in the IEEE 32 bit-floating point representation format. Describe each step of conversion.",
        "answer": "300.5625 = 100101100.1001. Normalized: 1.001011001001×2^8. IEEE: Sign=0, Exponent=8+127=135=10000111, Mantissa=00101100100100...0.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Data Representation",
        "subtopic": "IEEE 754 Format",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IEEE 754",
            "floating point",
            "32-bit",
            "normalization",
            "300.5625"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Find out quotient and remainder of the division -21/8 by applying signed binary division using restoring algorithm.",
        "answer": "Convert -21 to 2's complement. Apply restoring division: divide by 8. Quotient=-2 (with correction for signed), Remainder=-5. Restoring steps: shift, subtract, restore if negative.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 15,
        "difficulty": "hard",
        "keywords": [
            "restoring",
            "signed division",
            "-21/8",
            "quotient",
            "remainder"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the memory format of IAS computer for data representation and instructions. Draw the architecture of the IAS Computer and briefly describe the importance of MAR, MBR, PC, and IBR register.",
        "answer": "IAS: 40-bit word, two 20-bit instructions. Architecture has MAR (memory address), MBR (memory buffer), PC (program counter), IBR (instruction buffer register). Each stores intermediate fetch/execute data.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "IAS Computer",
        "subtopic": "IAS Architecture",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "IAS",
            "MAR",
            "MBR",
            "PC",
            "IBR",
            "architecture"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "With a suitable diagram explain how the instructions are executed within IAS machine.",
        "answer": "IAS executes via fetch cycle (MAR←PC, MBR←Memory, IR←left instruction, IBR←right) and execute cycle (decode IR, execute operation, update registers/memory).",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "IAS Computer",
        "subtopic": "Instruction Execution",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IAS",
            "fetch cycle",
            "execute cycle",
            "instruction",
            "diagram"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Convert the following numbers into the floating-point repartition using IEEE 754: 32-bit format. (a) 2B3AH (b) 16.125",
        "answer": "2B3AH=0010 1011 0011 1010, convert to decimal then IEEE 754. 16.125=10000.001, normalize: 1.0000001×2^4, Sign=0, Exp=131=10000011, Mantissa=0000001000...0.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Data Representation",
        "subtopic": "IEEE 754 Format",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IEEE 754",
            "floating point",
            "2B3AH",
            "16.125",
            "conversion"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "How to represent the signed integer numbers? Perform arithmetic addition and subtraction using 2's complement with suitable examples. Explain the process of identifying overflow condition during binary addition.",
        "answer": "2's complement: invert bits + 1 for negative. Overflow: if same-sign operands produce different-sign result, e.g., 127+1 overflows in 8-bit. Example: (+34)+(-15)=+19.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Data Representation",
        "subtopic": "Complement Arithmetic",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "2s complement",
            "overflow",
            "signed integer",
            "addition",
            "subtraction"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Draw the flowchart of the restoring algorithm and perform the calculations for 15/5. Discuss each step in detail.",
        "answer": "Restoring division flowchart: initialize AQ=0|15, M=5. Shift left, subtract M, if positive set Q=1, else restore Q=0. Result: quotient=3, remainder=0.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "restoring",
            "division",
            "flowchart",
            "15/5",
            "quotient"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "a) Discuss different functional units of a digital computer system with its block diagram. b) Justify whether present day computers are the combination of both Harvard and Von-Neumann concepts or not.",
        "answer": "a) Functional units: ALU, Control Unit, Memory, I/O. b) Modern computers use Harvard-like separate caches but Von Neumann unified memory, combining both concepts.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Computer Organization",
        "subtopic": "Computer Components",
        "type": "theory",
        "marks": 10,
        "difficulty": "easy",
        "keywords": [
            "functional units",
            "Harvard",
            "Von Neumann",
            "ALU",
            "computer"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Draw the flow chart and demonstrate the division approach using the non-restoring algorithm to divide 11 by 3.",
        "answer": "Non-restoring division: shift left, subtract if A≥0, add if A<0. 11÷3: Quotient=3, Remainder=2. Final correction applied if remainder negative.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "non-restoring",
            "division",
            "flowchart",
            "11/3",
            "algorithm"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "How to represent the signed integer numbers? Perform arithmetic operation in binary using sign magnitude and 2's complement representation (i) (+34) + (-15) (ii) (-34) – (-15)",
        "answer": "(i) 34+(-15)=19. 2's complement: 00100010+11110001=00010011=19. (ii) -34-(-15)=-19. Convert and add using 2's complement.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Data Representation",
        "subtopic": "Complement Arithmetic",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "sign magnitude",
            "2s complement",
            "signed integer",
            "addition",
            "subtraction"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Use the Booth algorithm to multiply 25(multiplicand) by 15(multiplier), where each number is represented by 6 bits.",
        "answer": "25=011001, 15=001111. Apply Booth's algorithm with 6-bit representation. Check bit pairs, add/subtract, shift right. Result=375=0101110111.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Booth Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "Booth",
            "multiplication",
            "25x15",
            "6-bit",
            "algorithm"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "The IAS operates by repetitively performing an instruction cycle, which consists of two sub-cycles: a fetch cycle and an execute cycle. On the IAS, describe the tasks accomplished during the fetch cycle and execute cycle.",
        "answer": "Fetch: MAR←PC, MBR←Memory[MAR], IR←MBR(left), IBR←MBR(right), PC←PC+1. Execute: decode IR, compute EA, load operands, perform ALU operation, store result.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "IAS Computer",
        "subtopic": "Instruction Execution",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IAS",
            "fetch cycle",
            "execute cycle",
            "MAR",
            "MBR"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What is the distinction between computer organization and computer architecture. List and briefly define the main structural components of a computer.",
        "answer": "Architecture: programmer-visible attributes (ISA, data types). Organization: implementation (control signals, interfaces). Structural components: CPU, main memory, I/O, system bus.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Computer Organization",
        "subtopic": "Architecture vs Organization",
        "type": "definition",
        "marks": 10,
        "difficulty": "easy",
        "keywords": [
            "architecture",
            "organization",
            "ISA",
            "CPU",
            "memory"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Define and explain IAS computer and its memory format. Write an IAS program to compute the results of the following equation Y=(B+C)/D. Assume that B, C, and D are stored in memory location 1001, 1002, and 1003 respectively.",
        "answer": "IAS: 40-bit words, two 20-bit instructions. Program: LOAD M(1001), ADD M(1002), STOR temp, LOAD temp, DIV M(1003), STOR result.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "IAS Computer",
        "subtopic": "IAS Assembly Programming",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IAS",
            "memory format",
            "program",
            "equation",
            "LOAD"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Explain the IEEE single and double precision standard of floating point representation. Convert -14.25D in single and double precision format.",
        "answer": "Single: 32-bit (1+8+23). Double: 64-bit (1+11+52). -14.25=-1110.01, normalized=-1.11001×2^3. Single: 1|10000010|11001000...0. Double: same with extended mantissa.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Data Representation",
        "subtopic": "IEEE 754 Format",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IEEE 754",
            "single precision",
            "double precision",
            "-14.25",
            "floating point"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Represent -73 and +65 in twos complement form using eight bits. Perform (+70) + (+80) and (-70) + (-80) with binary numbers in twos complement representation. Use eight bits to accommodate each number together with its sign.",
        "answer": "-73: 10110111. +65: 01000001. (+70)+(+80)=150 overflows 8-bit. (-70)+(-80)=-150 overflows. Detect overflow when carry into MSB ≠ carry out of MSB.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Data Representation",
        "subtopic": "Complement Arithmetic",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "twos complement",
            "8-bit",
            "overflow",
            "addition",
            "signed"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Use the Booth algorithm to multiply 25 by 15. Represent each number using 6 bits.",
        "answer": "25=011001, 15=001111 in 6-bit. Apply Booth's step-by-step: examine LSB pairs, add/subtract, shift. Final result = 375.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-1",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Booth Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "Booth",
            "25x15",
            "6-bit",
            "multiplication",
            "algorithm"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Perform division of 16 by 7 using non-restoring algorithm. Mention all the steps clearly.",
        "answer": "Non-restoring: 16÷7. Quotient=2, Remainder=2. Steps involve shift, add/subtract based on sign of partial remainder, final correction step.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "non-restoring",
            "division",
            "16/7",
            "quotient",
            "algorithm"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Estimate and draw the lower order flag register that will be generated after the following program execution: MOV AL, 78H; MOV BL, 67H; XOR AL, BL",
        "answer": "78H XOR 67H = 1FH. Flags: ZF=0 (result≠0), SF=0 (bit7=0), PF=1 (even parity), CF=0, AF=0, OF=0. Draw 8-bit flag register.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 2",
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Flag Register Updates",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "flags",
            "XOR",
            "8086",
            "flag register",
            "ZF",
            "SF"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Write a program to swap the lower and higher bytes of 10 data stored in the memory which starts from 2000H offset address in a segment where the starting address is 50000H.",
        "answer": "Load each word from 50000H:2000H, swap AL and AH using XCHG or rotate, store back. Repeat 10 times using loop counter in CX.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Byte Swap",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "swap",
            "byte",
            "memory"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Write a program to count the number of '0's and '1's in a 8 bit data which is stored in the memory location 3000H:1000H. The results should be stored in 3000H:2000H",
        "answer": "Load byte, use rotate and check carry bit in loop to count 1s (CX). 0s = 8 - count of 1s. Store count of 0s and 1s at 3000H:2000H.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Bit Counting",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "bit counting",
            "rotate",
            "carry"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Perform division of 16 by -7 using restoring algorithm. Mention all the steps clearly.",
        "answer": "Convert -7 to 2's complement. Restoring division: shift, subtract, restore if negative. Quotient=-2, Remainder=2 (with sign correction for signed division).",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "restoring",
            "division",
            "16/-7",
            "signed",
            "quotient"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Write an efficient program without using string instructions to transfer a string of 16 data bytes from offset 0200H to 0300H in the data segment whose initial address is 70000H.",
        "answer": "Use SI=0200H, DI=0300H, CX=16. Loop: MOV AL,[SI], MOV [DI],AL, INC SI, INC DI, DEC CX, JNZ loop.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "String Transfer",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "block transfer",
            "without string",
            "loop"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Write a program to get Factorial of 10 numbers stored from the starting location 4000H:1000H. The results should be stored in 4000H:2000H",
        "answer": "Loop through 10 numbers, for each compute factorial using inner loop (MUL instruction), store result at destination segment. Use CX for outer counter.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Factorial Computation",
        "type": "numerical",
        "marks": 15,
        "difficulty": "hard",
        "keywords": [
            "8086",
            "assembly",
            "factorial",
            "loop",
            "MUL"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Perform division of 29/7 using non-restoring algorithm. Mention all the steps using a proper Table.",
        "answer": "29÷7 using non-restoring: Quotient=4, Remainder=1. Tabular steps: shift left, subtract if A≥0, add if A<0, set Q bit accordingly, correct if final remainder negative.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "non-restoring",
            "division",
            "29/7",
            "table",
            "algorithm"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Two floating points numbers are in the format X = Xs × B^XE and Y = Ys × B^YE. Where Xs = 1011 and Ys = 0111, XE = 1101 and YE = 1100. Show the operation X ÷ Y and compute the result using Unsigned Binary Division Restoring Algorithm.",
        "answer": "Xs/Ys=1011/0111. Exponent: XE-YE=1101-1100=0001. Apply restoring division on mantissas. Result mantissa = quotient, exponent = difference, combine.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Floating Point Division",
        "type": "numerical",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "floating point",
            "division",
            "restoring",
            "mantissa",
            "exponent"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "For the following instructions, explain the computation of the final memory address of a physical memory location of the operands. Also mention the corresponding addressing mode. Code Segment Register (CS) = 4000h; IP = 0305h; BX = 0702h; DI = 0202h; Data Segment Register (DS) = 6000h; DL = 8Bh; SI = 0302h. 1) AND AL, [SI] 2) XCHG DL, 00A1h[BX][DI] 3) MOV DH, [BX+DI] 4) ADD BX, [2005h] 5) INC [BX][SI]",
        "answer": "1) SI: PA=60000+0302=60302H (Register Indirect). 2) PA=DS×10+BX+DI+A1=6+0702+0202+00A1 (Based Indexed). 3) PA=DS+BX+DI. 4) Direct. 5) Based Indexed.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Addressing Modes",
        "type": "numerical",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "physical address",
            "addressing mode",
            "CS",
            "DS",
            "effective address"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Find out the content of the relevant registers and memory after the execution of each instruction of the following program in 8086 where memory locations have following contents [7011h]=22h; [7012h]=33h; [7013h]=44h; [7014h]=BBh. MOV DX, 5004h; MOV AH, [7012h]; ADD DL, AL; SUB AH, 0Ch; XCHG DL, [7011h]; MOV CL, AL; MOV CH, DH; XOR DH, CL; INC DL; MUL CL",
        "answer": "Trace each instruction: MOV DX,5004H → DX=5004H. MOV AH,[7012H] → AH=33H. ADD DL,AL, SUB AH, XCHG, MUL etc. update registers step by step.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Instruction Execution",
        "type": "numerical",
        "marks": 15,
        "difficulty": "hard",
        "keywords": [
            "8086",
            "register trace",
            "instruction execution",
            "memory",
            "flags"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Perform division of 17 by -7 using restoring algorithm. Mention all the steps clearly.",
        "answer": "Convert -7 to 2's complement. Restoring division: quotient=-2, remainder=3. Steps involve initialization, shift, subtract divisor, restore if negative, repeat.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "restoring",
            "signed division",
            "17/-7",
            "quotient",
            "remainder"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Perform division of 14/5 and 14/-5 using restoring algorithm. Mention all the steps using proper Table. Also mention the difference between them.",
        "answer": "14÷5: Quotient=2, Remainder=4. 14÷-5: Quotient=-2, Remainder=4 (sign adjusted). Difference: signed divisor requires 2's complement and quotient sign correction.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "restoring",
            "division",
            "signed",
            "14/5",
            "14/-5"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What are the buses used in the Microprocessor? Draw the single bus structure.",
        "answer": "Buses: data bus (transfers data), address bus (specifies location), control bus (timing/control). Single bus structure connects all units (CPU, memory, I/O) to one shared bus.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Computer Organization",
        "subtopic": "Bus Structure",
        "type": "theory",
        "marks": 10,
        "difficulty": "easy",
        "keywords": [
            "bus",
            "data bus",
            "address bus",
            "control bus",
            "single bus"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Draw and explain the internal hardware architecture of the 8086 microprocessor with a neat diagram.",
        "answer": "8086 architecture: BIU (contains segment registers, IP, 6-byte queue, address generation) and EU (ALU, general purpose registers, flags). BIU fetches while EU executes.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Microprocessor Architecture",
        "subtopic": "8086 Block Diagram",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "BIU",
            "EU",
            "architecture",
            "internal hardware"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Write a program to move the contents of the memory location 0500H to register BX and to CX. Add immediate byte 05H to the data residing in the memory location, whose address is computed using DS=2000H and offset=0600H. Store the result of the addition at 0700H. Assume that the data is located in the segment specified by the data segment register DS which contains 2000H.",
        "answer": "MOV BX,[0500H]; MOV CX,BX; MOV AX,DS; ADD AX,[DS:0600H]; ADD AX,05H; MOV [DS:0700H],AX.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Data Transfer",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "MOV",
            "ADD",
            "memory addressing"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Discuss in detail the architecture of the IAS computer. With a suitable diagram explain how the instructions are executed within this machine.",
        "answer": "IAS has memory, AC, MQ, MAR, MBR, PC, IR, IBR. Fetch: copy instruction from memory to IR. Execute: decode, compute EA, perform operation using AC and memory.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "IAS Computer",
        "subtopic": "IAS Architecture",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "IAS",
            "architecture",
            "fetch",
            "execute",
            "diagram"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Carry out the calculation steps for the 4-bit binary division of positive numbers 1001/0100 (i.e., 9/4) using the non-restoring division algorithm.",
        "answer": "9÷4=2 remainder 1. Non-restoring: shift AQ, subtract M if A≥0 else add, set Q bit. Tabulate steps. Final correction if remainder negative.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 2",
        "covered_modules": [
            "Module 2"
        ],
        "syllabus_scope": "partial",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "non-restoring",
            "division",
            "4-bit",
            "9/4",
            "binary"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Define Computer architecture and computer organization. Justify whether a common instruction set supports different architecture.",
        "answer": "Architecture: ISA visible to programmer. Organization: physical implementation. Yes, same ISA (x86) can have different organizations (pipelining, cache design).",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 1",
        "covered_modules": [
            "Module 1"
        ],
        "syllabus_scope": "partial",
        "topic": "Computer Organization",
        "subtopic": "Architecture vs Organization",
        "type": "definition",
        "marks": 10,
        "difficulty": "easy",
        "keywords": [
            "computer architecture",
            "organization",
            "ISA",
            "instruction set",
            "implementation"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What are the functions of the Execution unit and Bus Interface unit? Explain their utility by taking five instructions as an example.",
        "answer": "BIU: fetches instructions, manages segment registers, generates physical addresses. EU: decodes and executes instructions, manages ALU and registers. Example: MOV, ADD, SUB, JMP, CMP.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Microprocessor Architecture",
        "subtopic": "BIU and EU",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "BIU",
            "EU",
            "8086",
            "fetch",
            "execute"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Write a program for 8086 microprocessor to reverse the order of 10 numbers stored at 5000h using only stack and its related instructions.",
        "answer": "Push all 10 numbers from 5000H to stack, then pop them back into 5000H in reverse order using PUSH and POP instructions with loop counter.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Stack Operations",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "stack",
            "PUSH",
            "POP",
            "reverse"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Discuss the addressing modes of 8086 with suitable examples.",
        "answer": "Register, Immediate, Direct, Register Indirect, Based, Indexed, Based Indexed. Example: MOV AX, [BX+SI+4] uses Based Indexed addressing.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Addressing Modes",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "addressing modes",
            "8086",
            "examples",
            "indexed",
            "register"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What is RS232 protocol? Discuss the working of RS232 hardware and software handshaking process.",
        "answer": "RS232 is a serial communication standard. Hardware handshaking uses RTS/CTS signals. Software handshaking uses XON/XOFF characters for flow control between devices.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "I/O Organization",
        "subtopic": "Serial Communication",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "RS232",
            "handshaking",
            "serial",
            "RTS",
            "CTS"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Calculate the effective address of the memory location: a) When the data is stored at 2222 H : 0016 H b) After the following operation MOV AX, 2000H [BX] [SI]",
        "answer": "a) PA=2222H×10+0016H=22236H. b) PA=DS×10+BX+SI+2000H (based indexed with displacement).",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Microprocessor Architecture",
        "subtopic": "Physical Address Calculation",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "effective address",
            "physical address",
            "segment",
            "offset",
            "MOV"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "The 8 bytes of data are stored from memory location 0200H to 0207H in the segment 5000H. Write a program to transfer the block of data and store it in reverse direction to location 0400H to 0407H in the segment 5000H.",
        "answer": "SI=0207H, DI=0407H, CX=8. Loop: MOV AL,[SI], MOV [DI],AL, DEC SI, INC DI, DEC CX, JNZ loop.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Block Transfer",
        "type": "numerical",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "reverse transfer",
            "memory",
            "loop",
            "segment"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "State and explain the different instruction formats of 8086.",
        "answer": "8086 instruction formats: zero-operand (HLT), one-operand (INC AX), two-operand (ADD AX,BX), immediate (MOV AX,05H). Variable length 1-6 bytes with opcode, mod-reg-r/m, displacement, immediate fields.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Instruction Formats",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "instruction format",
            "opcode",
            "operand",
            "mod-reg-rm"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Write a program to sort an 8-bit data array in ascending order. The array consists of 5 numbers starting from location 3000H: 4000H.",
        "answer": "Use bubble sort: nested loops, compare adjacent elements using CMP, swap using XCHG if out of order, repeat until sorted.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Sorting",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "sorting",
            "bubble sort",
            "ascending"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the different types of Interrupt signals with standard format for microprocessors 8086.",
        "answer": "Types: software (INT n), hardware (INTR, NMI). INTR is maskable; NMI is not. Interrupt processing: push flags, CS, IP; load ISR address from IVT; execute ISR; IRET.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Interrupt Handling",
        "subtopic": "Interrupt Types",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "interrupt",
            "8086",
            "INTR",
            "NMI",
            "ISR"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Write an Assembly Language Programming (ALP) to find factorial of Ten(10) for 8086.",
        "answer": "MOV AX,1; MOV CX,10; LOOP: MUL CX; DEC CX; JNZ LOOP. Result in DX:AX pair after successive multiplications.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Factorial Computation",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "factorial",
            "assembly",
            "MUL",
            "loop"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "What are the components of an RS232 system? How does RS232 communication work?",
        "answer": "RS232 components: DTE (Data Terminal Equipment), DCE (Data Communication Equipment), RS232 cable, connector. Works by transmitting serial bits with start, data, parity, stop bits.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "I/O Organization",
        "subtopic": "Serial Communication",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "RS232",
            "DTE",
            "DCE",
            "serial",
            "communication"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Discuss the architecture of 8086 with the proper diagram. Mention the total number of registers of 8086 and show the manner in which they are grouped.",
        "answer": "8086 has 14 registers: 4 general purpose (AX,BX,CX,DX), 4 segment (CS,DS,SS,ES), 2 pointer (SP,BP), 2 index (SI,DI), IP, flags. Architecture shows BIU and EU units.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Microprocessor Architecture",
        "subtopic": "Register Set",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "registers",
            "grouped",
            "BIU",
            "EU"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What are various addressing modes? Explain with help of suitable example.",
        "answer": "Register, Immediate, Direct, Register Indirect, Based, Indexed, Based Indexed, Relative addressing modes. Example: MOV AX, [BX] is register indirect addressing.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Addressing Modes",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "addressing modes",
            "8086",
            "register indirect",
            "based indexed",
            "examples"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Discuss the need of handshaking protocol in a communication process. With suitable diagram explain the handshaking involved within RS-232 protocol.",
        "answer": "Handshaking prevents buffer overflow by ensuring sender waits for receiver readiness. RS-232 uses RTS/CTS hardware signals or XON/XOFF software protocol for flow control.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "I/O Organization",
        "subtopic": "Handshaking",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "handshaking",
            "RS232",
            "RTS",
            "CTS",
            "flow control"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "What are Interrupts and Interrupt Service Routine in 8086 architecture? With a suitable example, explain the procedure adopted to handle the user defined interrupts in 8086 microprocessor.",
        "answer": "Interrupts: signals to CPU for service. ISR: code to handle interrupt. Steps: receive interrupt, push flags/CS/IP, load ISR from IVT, execute ISR, IRET to return.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Interrupt Handling",
        "subtopic": "ISR Handling",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "interrupt",
            "ISR",
            "8086",
            "IVT",
            "IRET"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the methodology used to decode the assembly language programs within 8086 microprocessor. Give examples to support the diversity present in decoding the instructions using the above methodology.",
        "answer": "8086 decodes using opcode byte, MOD-REG-R/M byte, SIB, displacement, and immediate fields. Each instruction encoded with variable length. EU decodes and routes to ALU or memory access logic.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Instruction Decoding",
        "type": "theory",
        "marks": 15,
        "difficulty": "hard",
        "keywords": [
            "decoding",
            "8086",
            "opcode",
            "MOD-REG-RM",
            "instruction format"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Write an effective 8086 assembly language program to implement the following function: F(x,y) = x! + y! where {x, y} are the 8-bit binary numbers stored at memory location 1020H and 2010H, and {x!, y!} are their respective factorials. Additionally, store the resultant function value at a memory location 3020H.",
        "answer": "Load x and y, compute factorial of each using inner loop with MUL, add factorials, store at 3020H using MOV instruction.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Factorial Computation",
        "type": "numerical",
        "marks": 15,
        "difficulty": "hard",
        "keywords": [
            "8086",
            "factorial",
            "assembly",
            "function",
            "memory"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "The alphabet 'B' of a keyboard is pressed which is connected to the INTR pin of an 8086 processor. Explain the steps associated to execute the interrupt requested through keyboard. Write a program to initialize the keyboard interrupt in vector table with interrupt vector 52H. The ISR of the keyboard interrupt is stored in offset address 4032H in data segment with segment address 2000H.",
        "answer": "Steps: INTR raised, CPU finishes current instruction, IF=1, pushes flags/CS/IP, reads vector 52H from IVT (address 52H×4), loads CS:IP=2000H:4032H, executes ISR.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 3",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Interrupt Handling",
        "subtopic": "ISR Handling",
        "type": "numerical",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "interrupt",
            "8086",
            "INTR",
            "IVT",
            "keyboard ISR"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Perform the -14/11 using restoring signed division algorithm.",
        "answer": "-14÷11: Convert -14 to 2's complement. Apply restoring division, quotient=-1, remainder=-3 (with sign correction). Sign of remainder matches dividend sign.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 2",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "restoring",
            "signed division",
            "-14/11",
            "quotient",
            "remainder"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the micro operations of the following instructions of 8086 and IAS computer: a. MOV AX, BX b. AND AX, [1000H] c. STOR M(200)",
        "answer": "a. MOV AX,BX: AX←BX (register transfer). b. AND AX,[1000H]: MAR←DS:1000H, MBR←Memory, AX←AX AND MBR. c. STOR M(200): MAR←200, MBR←AC, Memory←MBR.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Micro-operations",
        "type": "theory",
        "marks": 12,
        "difficulty": "medium",
        "keywords": [
            "micro-operations",
            "MOV",
            "AND",
            "STOR",
            "8086",
            "IAS"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Give a detailed description about Interrupt Vectors. Draw a circuit diagram to show how a device with interrupt vector 45H can be connected on an 8088 microprocessor system. Using the Interrupt Vector Table shown below, determine the address of the ISR of a device with interrupt vector 45H.",
        "answer": "Interrupt vector 45H: IVT address = 45H×4 = 114H. ISR address stored at memory locations 114H-117H (offset then segment). Circuit shows device connected to INTR pin via priority encoder.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 3",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Interrupt Handling",
        "subtopic": "Interrupt Vector Table",
        "type": "numerical",
        "marks": 15,
        "difficulty": "hard",
        "keywords": [
            "interrupt vector",
            "IVT",
            "8088",
            "ISR",
            "45H"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Consider the division of two signed numbers, -24 (dividend) and 5 (divisor), using the restoring algorithm.",
        "answer": "-24÷5: Convert -24 to 2's complement. Apply restoring division. Quotient=-4, Remainder=-4. Sign correction: quotient sign = XOR of dividend and divisor signs.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 2",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "restoring",
            "signed division",
            "-24/5",
            "quotient",
            "algorithm"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "List the sequence of micro-operations and corresponding active control signals of the following instructions in a tabular form for the processor shown in the below figure. a) ADD R1, [5000H] b) MOV R1, [R2] c) Jump if AC = 0",
        "answer": "a) ADD R1,[5000H]: Fetch (MAR←PC, IR←Mem), Execute (MAR←5000H, MBR←Mem, R1←R1+MBR). b) MOV R1,[R2]: MAR←R2, R1←Mem[MAR]. c) JZ: IF AC=0, PC←target.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Micro-operations",
        "type": "theory",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "micro-operations",
            "control signals",
            "ADD",
            "MOV",
            "jump"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Consider a machine with a byte addressable main memory of 2^16 bytes and block size of 8 bytes. Assume that a direct mapped cache consisting of 32 lines is used with this machine. a. How is a 16-bit memory address divided into set number, block number, and location number? b. Into what line would bytes with each of the following addresses be stored? 0001 0001 0001 1011 and 1100 0011 0011 0100 c. Suppose the byte with address 0001 1010 0001 1010 is stored in the cache. What are the addresses of the other bytes stored along with it? d. How many total bytes of memory can be stored in the cache?",
        "answer": "a) Tag=8 bits, line=5 bits, offset=3 bits. b) Extract line field from each address. c) Same block, addresses differ only in offset bits. d) 32 lines × 8 bytes = 256 bytes.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 5",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Memory Organization",
        "subtopic": "Direct Mapped Cache",
        "type": "numerical",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "direct mapped",
            "cache",
            "block",
            "tag",
            "16-bit address"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "A processor has 64 GB of RAM and 2MB of cache memory. If the size of the cache block is 128 bytes, then explain the mapping structure using 32-way associative mapping. Find: Number of searches, Number of blocks in a set, Number of blocks in the RAM, Number of sets in the RAM, Tag size, Memory address structure.",
        "answer": "32-way: 32 blocks/set. Cache: 2MB/128B=16384 blocks, 512 sets. RAM blocks=64GB/128B=512M. Tag=36-9-7=20 bits. Searches=32 per access.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 5",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Memory Organization",
        "subtopic": "Cache Mapping",
        "type": "numerical",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "32-way associative",
            "cache",
            "64GB RAM",
            "tag size",
            "block"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Design a microcontroller instruction pipeline to execute a program which has 6 instructions. Each instruction has 5 pipeline stages in the following order – Instruction Fetch (IF), Instruction Decode (ID), Execute (Ex), Memory Access (MEM) and Register Write Back (WB). The fetch operation takes 1 clock cycle, decode 1 cycle, memory access 2 cycles and register write back 1 cycle. The execution takes (in order): 2, 3, 1, 3, 2, 1 clock cycles. a) Calculate total clock cycles using pipeline. b) If the microcontroller is given a clock with input clock frequency 1.5 GHz, what is the maximum clock frequency?",
        "answer": "a) Total = (5 + 6 - 1) + stalls from execution variations ≈ max(stage delays) determines cycle. b) Max freq = 1.5GHz / largest_stage_cycles.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 6",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Pipelining",
        "subtopic": "Pipeline Performance",
        "type": "numerical",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "pipeline",
            "5-stage",
            "clock cycles",
            "frequency",
            "execution"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the execution cycle of each of the following instructions in terms of micro-operations and their associated control signals: JMP 200 and CMP R1. JMP 200 will start executing from the address given in the instruction and CMP R1 will compare the registers R1 and AC and if both are equal the next two instructions are skipped. Design a control circuitry for all the control signals for both the instructions using minimum logic gates.",
        "answer": "JMP 200: Fetch, then PC←200. CMP R1: Fetch, AC-R1, set flags, if equal skip PC+2. Control signals from decoder + timing logic implemented with AND/OR gates.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Hardwired Control",
        "type": "derivation",
        "marks": 12,
        "difficulty": "hard",
        "keywords": [
            "JMP",
            "CMP",
            "control signals",
            "logic gates",
            "micro-operations"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Given a Pentium processor with the following configuration: Size of Main Memory 8GB, Size of Cache Memory 16KB, Size of Cache Block 128 Bytes. A Fully Associative mapping is employed. Explain the mapping technique with suitable diagrams. Then find the Tag Size, Number of Searches, Method of Searching.",
        "answer": "Fully associative: any block maps to any cache line. Cache: 16KB/128B=128 lines. Tag=33-7=26 bits (8GB=33-bit address). Searches: 128 comparisons (all lines checked).",
        "year": 2023,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 5",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Memory Organization",
        "subtopic": "Cache Mapping",
        "type": "numerical",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "fully associative",
            "cache",
            "tag size",
            "16KB",
            "8GB"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "A patient's daily temperature is measured by a digital thermometer in a hospital for 14 days. The thermometer readings are stored in the memory starting from 2000H:60D0H of a computer with 8086-microprocessor. After 14 days, if the average temperature exceeds 101F, the patient considered to be in serious category otherwise declared normal. Write an assembly language program for finding out if the patient is serious or normal. In case of serious condition, store FF in 2000H:60E0 otherwise store AA in same location.",
        "answer": "Sum 14 readings, divide by 14 for average. Compare with 101. If greater, store FFH at 2000H:60E0; else store AAH at same address.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 3",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Assembly Programming",
        "subtopic": "Conditional Operations",
        "type": "numerical",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "8086",
            "assembly",
            "average",
            "conditional",
            "memory"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Assume an Intel processor has following memory configuration: Size of main memory 8 GB, Size of cache memory 64 KB, Size of a cache block 128 Bytes. A cache mapping technique is used which provides exactly 8 searches to find a hit or miss. Find the Tag size, number of searches, number of blocks in a set, number of sets in main memory, memory address structure and method of searching required for the mapping.",
        "answer": "8-way set-associative. Cache: 64KB/128B=512 blocks, 512/8=64 sets. Set bits=6, offset=7, tag=33-6-7=20 bits. 8 comparisons per access.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 5",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Memory Organization",
        "subtopic": "Cache Mapping",
        "type": "numerical",
        "marks": 15,
        "difficulty": "hard",
        "keywords": [
            "8-way associative",
            "cache",
            "8GB",
            "64KB",
            "tag size"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Discuss about 5-stage parallel pipeline architecture and how it provides temporal parallelism. Discuss the data hazard using w.r.t following example and indicate the instructions may cause data hazard in a 3-stages pipeline processor: MOV AH, 20H; INC [60F0H]; JZ Lable1; MOV [60F0H], AH; ADD CL, DH; DEC [60A3H]; SUB DH, [60A3H]; Lable1: XOR AH, DH; MOV[2002H],AH",
        "answer": "5-stage pipeline: IF, ID, EX, MEM, WB. Data hazard: INC and MOV [60F0H] cause RAW hazard. ADD CL,DH depends on prior result. Use forwarding or stalling to resolve.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 6",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Pipelining",
        "subtopic": "Hazards",
        "type": "theory",
        "marks": 10,
        "difficulty": "hard",
        "keywords": [
            "5-stage pipeline",
            "data hazard",
            "RAW",
            "forwarding",
            "temporal parallelism"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What will be the content of AX register, and which flag(s) will be set if you execute the below program? MOV AX, 5; SUB AX, 3; CMP AX, 0; JZ zero_flag_set; JS sign_flag_set; NOP; HLT; zero_flag_set: MOV AH, 2; HLT; sign_flag_set: MOV AH, 5; HLT",
        "answer": "AX=5-3=2. CMP 2,0: ZF=0, SF=0. JZ not taken, JS not taken. NOP, HLT. AX=2, AH=0, no jump taken.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Instruction Set",
        "subtopic": "Flag Register Updates",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "AX register",
            "flags",
            "JZ",
            "JS",
            "CMP"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Write a program in 8086 assembly language to add two 8-bit numbers. The two 8-bit numbers are stored in memory locations 1000H and 1001H. After addition store the result in memory location 1002H.",
        "answer": "MOV AL,[1000H]; ADD AL,[1001H]; MOV [1002H],AL. Handles 8-bit addition; carry goes to AH if overflow occurs.",
        "year": 2023,
        "subject": "COA",
        "exam_type": "CAT-2",
        "module": "Module 3",
        "covered_modules": [
            "Module 3"
        ],
        "syllabus_scope": "partial",
        "topic": "Assembly Programming",
        "subtopic": "Arithmetic Operations",
        "type": "numerical",
        "marks": 10,
        "difficulty": "easy",
        "keywords": [
            "8086",
            "assembly",
            "addition",
            "8-bit",
            "memory"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Write a program to convert gray numbers into binary. where 8-bit number stored at memory location 3000 and store result into 6000 memory address.",
        "answer": "Gray to binary: MSB same. Each bit = XOR of previous binary bit and current gray bit. Implement using rotate and XOR instructions in a loop.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 3",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Assembly Programming",
        "subtopic": "Code Conversion",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "gray code",
            "binary",
            "XOR",
            "rotate"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Write a program to find the average score (runs/over) of a batter for 3 overs. The runs of the batter are stored at the memory locations starting from 2000H. The output score should be stored at the memory location 3000H. Assume suitable data wherever necessary and mention the same.",
        "answer": "Load 3 values from 2000H, ADD all, divide by 3 using DIV instruction, store quotient at 3000H.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 3",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Assembly Programming",
        "subtopic": "Arithmetic Operations",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "average",
            "DIV",
            "memory"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Demonstrate the hardware implementation of addition and subtraction of following signed numbers x = 12 and y = 21 and explain its operation.",
        "answer": "Add using full adder hardware. x=00001100, y=00010101. Sum=00100001=33. Subtraction: 2's complement of y, add. x-y=12-21=-9=11110111 in 8-bit 2's complement.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 1",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "ALU Hardware",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "hardware",
            "addition",
            "subtraction",
            "signed",
            "twos complement"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Discuss the flowchart of Booth's Algorithm for multiplication and compute the multiplication of (+15) * (-13) using Booth's Algorithm.",
        "answer": "Booth's flowchart: init A=0, Q-1=0. Check Q0,Q-1 pair: 10→sub, 01→add, else shift. (+15)×(-13)=-195. Apply 5-bit Booth steps.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 2",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "Booth Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "Booth",
            "multiplication",
            "+15 x -13",
            "flowchart",
            "algorithm"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Demonstrate the division approach using a non-restoring algorithm to divide -17 by 4.",
        "answer": "-17÷4: Convert -17 to 2's complement. Non-restoring steps: shift, add/subtract, correct if remainder negative. Quotient=-4, Remainder=-1.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 2",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "Division Algorithm",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "non-restoring",
            "division",
            "-17/4",
            "signed",
            "algorithm"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Consider a main memory of size 4MB that needs to be mapped with a cache memory of 64KB with a frame size of 8KB. For the given hardware specifications, design the memory mapping using an 8-way set associative method.",
        "answer": "Cache: 64KB/8KB=8 blocks. 8-way: 8 blocks/set → 1 set. Tag=22-3-0=19 bits. Physical address=22 bits. Searches=8 per access.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 5",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Memory Organization",
        "subtopic": "Cache Mapping",
        "type": "numerical",
        "marks": 15,
        "difficulty": "hard",
        "keywords": [
            "8-way associative",
            "cache",
            "4MB",
            "64KB",
            "memory mapping"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What are the limitations of a scalar pipelined processor? Explain pipelined superscalar processor of degree m=3 for four stages of instruction execution.",
        "answer": "Scalar pipeline limits: one instruction/cycle, hazards. Superscalar m=3: 3 instructions per cycle using 3 parallel pipelines, needs issue logic, register renaming, out-of-order execution.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 6",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Pipelining",
        "subtopic": "Superscalar Processor",
        "type": "theory",
        "marks": 15,
        "difficulty": "hard",
        "keywords": [
            "superscalar",
            "pipeline",
            "scalar limitations",
            "m=3",
            "parallel"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Consider a main memory associated with 22-bit physical address and a cache memory having 8KB space. For the given hardware, design the memory map using fully associative method considering frame size equal to 2KB.",
        "answer": "Fully associative: any block to any cache line. Cache: 8KB/2KB=4 lines. Offset=11 bits, Tag=22-11=11 bits. All 4 lines compared for each access. Method: associative search.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 5",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Memory Organization",
        "subtopic": "Cache Mapping",
        "type": "numerical",
        "marks": 15,
        "difficulty": "hard",
        "keywords": [
            "fully associative",
            "cache",
            "22-bit",
            "8KB",
            "2KB frame"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "What are the pipeline hazards that can cause a slowdown in the pipeline process? Briefly explain all of them with possible remedies.",
        "answer": "Structural: resource conflict → duplicate resources. Data: RAW/WAR/WAW → forwarding, stalling. Control: branch → branch prediction, delayed branching.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 6",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Pipelining",
        "subtopic": "Hazards",
        "type": "theory",
        "marks": 15,
        "difficulty": "medium",
        "keywords": [
            "pipeline hazards",
            "structural",
            "data",
            "control",
            "remedies"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Explain the algorithm for performing the multiplication of two numbers with multiplicand B=10111 and multiplier A=10011.",
        "answer": "Array or Booth's multiplication. B=10111=23, A=10011=19. Result=437. Shift-and-add: generate partial products, align and add all partial products.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 2",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Arithmetic",
        "subtopic": "Multiplication Hardware",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "multiplication",
            "B=10111",
            "A=10011",
            "shift-add",
            "partial products"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Describe the Wilke's micro programmed control unit. Also highlight its advantages and disadvantages.",
        "answer": "Wilke's design: control memory stores microinstructions, CMAR addresses control memory, CMBR holds current microinstruction. Advantages: flexible, easy to modify. Disadvantages: slower than hardwired.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Microprogrammed Control",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "Wilke",
            "microprogrammed",
            "control memory",
            "CMAR",
            "microinstructions"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Explain any one type of hardwired control unit with suitable diagram.",
        "answer": "Hardwired control: instruction decoder + timing circuit generate control signals. State machine sequences through fetch/decode/execute states. Fast but complex to modify.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Hardwired Control",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "hardwired control",
            "decoder",
            "timing",
            "state machine",
            "control signals"
        ],
        "frequency": 1,
        "importance": "high"
    },
    {
        "question": "Compare hardware and micro programmed control units? Also compare horizontal and vertical micro-instructions.",
        "answer": "Hardwired: fast, fixed, complex. Microprogrammed: flexible, slower. Horizontal microinstructions: wide word, many parallel control signals. Vertical: narrow word, uses decoders, fewer simultaneous operations.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Control Unit Comparison",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "hardwired",
            "microprogrammed",
            "horizontal",
            "vertical",
            "microinstruction"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Discuss how micro operations are organized to control a processor.",
        "answer": "Micro-operations are the smallest functional operations of a processor. They are organized into fetch, indirect, execute, interrupt cycles. Control unit sequences them using timing signals.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 4",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Control Unit",
        "subtopic": "Processor Organization",
        "type": "theory",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "micro-operations",
            "fetch cycle",
            "execute cycle",
            "timing",
            "control"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "Write a program to find the average score (runs/over) of a batter for 3 overs. The runs of the batter are stored at the memory locations starting from 2000H. The output score should be stored at the memory location 3000H.",
        "answer": "MOV SI,2000H; MOV CX,3; XOR AX,AX; ADD_LOOP: ADD AL,[SI]; INC SI; LOOP ADD_LOOP; MOV BL,3; DIV BL; MOV [3000H],AL.",
        "year": 2022,
        "subject": "COA",
        "exam_type": "FAT",
        "module": "Module 3",
        "covered_modules": [
            "Module 1",
            "Module 2",
            "Module 3",
            "Module 4",
            "Module 5",
            "Module 6"
        ],
        "syllabus_scope": "full",
        "topic": "Assembly Programming",
        "subtopic": "Arithmetic Operations",
        "type": "numerical",
        "marks": 10,
        "difficulty": "medium",
        "keywords": [
            "8086",
            "assembly",
            "average",
            "loop",
            "DIV"
        ],
        "frequency": 1,
        "importance": "medium"
    },
    {
        "question": "A division operation is performed using the Restoring Division Algorithm. The dividend is divided by 5. If the algorithm follows its standard steps, what will be the quotient and remainder after execution?",
        "answer": "The Restoring Division Algorithm works by repeatedly subtracting the divisor from the partial remainder. Steps: (1) Initialize: Load dividend into accumulator (A) and quotient register (Q). Set divisor (M). Count = number of bits. (2) Shift left: Shift the combined A-Q register left by 1 bit. (3) Subtract: A = A - M. (4) If A is negative (MSB=1), set Q0 = 0 and restore A = A + M. If A is positive (MSB=0), set Q0 = 1. (5) Decrement count and repeat until count = 0. (6) Final quotient is in Q, remainder is in A. For dividing by 5, at each step we check if the partial remainder >= 5. If yes, subtract 5 and shift a 1 into the quotient. If no, restore the value and shift a 0.",
        "type": "numerical",
        "topic": "Computer Arithmetic",
        "subtopic": "Restoring Division Algorithm",
        "difficulty": "hard",
        "keywords": [
            "restoring division",
            "division algorithm",
            "quotient",
            "remainder",
            "binary division",
            "computer arithmetic"
        ],
        "year": "2025",
        "marks": 10,
        "exam_type": "FAT",
        "module": "Module 2"
    },
    {
        "question": "A number is stored at memory location 2000H. Write an 8086 assembly language program to calculate the factorial of 6 using a loop. Store the result at memory location 2002H (higher byte) and 2003H (lower byte), since the factorial value can be large. Assume the number is 8-bit and the result is 16-bit.",
        "answer": "8086 Assembly Program for Factorial of 6:\n\nMOV SI, 2000H    ; Point to memory location containing the number\nMOV CL, [SI]     ; Load number (6) into CL\nMOV AX, 0001H    ; Initialize AX = 1 (result register)\n\nFACT_LOOP:\nMUL CL           ; AX = AX * CL\nDEC CL           ; CL = CL - 1\nJNZ FACT_LOOP    ; If CL != 0, repeat loop\n\nMOV [2002H], AH  ; Store higher byte of result\nMOV [2003H], AL  ; Store lower byte of result\nHLT              ; Halt execution\n\nExplanation: AX starts at 1. We multiply AX by CL (6), then decrement CL. Loop continues: 1*6=6, 6*5=30, 30*4=120, 120*3=360, 360*2=720, 720*1=720. Final AX = 720 = 02D0H. So 2002H stores 02H and 2003H stores D0H.",
        "type": "mixed",
        "topic": "8086 Assembly Programming",
        "subtopic": "Factorial Calculation Using Loop",
        "difficulty": "medium",
        "keywords": [
            "8086 assembly",
            "factorial",
            "loop",
            "MUL instruction",
            "memory addressing",
            "16-bit result"
        ],
        "year": "2025",
        "marks": 10,
        "exam_type": "FAT",
        "module": "Module 3"
    },
    {
        "question": "The register AL initially contains the value 5AH, and the Carry flag is initially set to 1, while the rest of the flags are assumed to be in their default initial state. The instruction RLC AL (Rotate Left through Carry) is executed four times consecutively. Determine the final value of AL after execution and analyze the effect on the Carry flag and any other affected flags.",
        "answer": "RLC (Rotate Left through Carry) rotates AL left through the carry flag. The MSB goes into CF, and the old CF goes into bit 0.\n\nInitial: AL = 5AH = 0101 1010, CF = 1\n\nExecution 1: CF(old)=1 goes to bit0, MSB(0) goes to CF.\nAL = 1011 0101 = B5H, CF = 0\n\nExecution 2: CF(old)=0 goes to bit0, MSB(1) goes to CF.\nAL = 0110 1010 = 6AH, CF = 1\n\nExecution 3: CF(old)=1 goes to bit0, MSB(0) goes to CF.\nAL = 1101 0101 = D5H, CF = 0\n\nExecution 4: CF(old)=0 goes to bit0, MSB(1) goes to CF.\nAL = 1010 1010 = AAH, CF = 1\n\nFinal: AL = AAH, CF = 1.\nThe Overflow Flag (OF) is affected when count=1 (OF = MSB XOR CF). Other flags like SF, ZF, PF are not affected by RLC.",
        "type": "numerical",
        "topic": "8086 Instruction Set",
        "subtopic": "Rotate Instructions and Flag Analysis",
        "difficulty": "hard",
        "keywords": [
            "RLC",
            "rotate left through carry",
            "carry flag",
            "AL register",
            "flag analysis",
            "bit rotation",
            "8086"
        ],
        "year": "2025",
        "marks": 10,
        "exam_type": "FAT",
        "module": "Module 3"
    },
    {
        "question": "Explain the instruction ADD R1, [R2] including the corresponding T-states, with a proper explanation of each micro-operation involved during execution.",
        "answer": "The instruction ADD R1, [R2] adds the contents of memory location pointed by R2 to R1.\n\nT-states and micro-operations:\n\nT1 (Fetch - MAR load): MAR <- PC; Transfer PC contents to Memory Address Register.\nT2 (Fetch - Memory Read): MBR <- M[MAR], PC <- PC + 1; Read instruction from memory, increment PC.\nT3 (Decode): IR <- MBR; Load instruction into Instruction Register. Decode opcode.\nT4 (Address Calculation): MAR <- R2; Load effective address from R2 into MAR.\nT5 (Operand Fetch): MBR <- M[MAR]; Read operand from memory location pointed by R2.\nT6 (Execute - ALU): TEMP <- MBR; R1 <- R1 + TEMP; ALU performs addition. Result stored in R1.\nT7 (Flag Update): Update flags (CF, ZF, SF, OF, PF) based on the result of addition.\n\nEach T-state represents one clock cycle. The control unit generates appropriate control signals at each step to enable the required data paths and operations.",
        "type": "theory",
        "topic": "Control Unit Design",
        "subtopic": "T-states and Micro-operations",
        "difficulty": "medium",
        "keywords": [
            "T-states",
            "micro-operations",
            "instruction cycle",
            "ADD instruction",
            "control signals",
            "fetch-decode-execute"
        ],
        "year": "2025",
        "marks": 10,
        "exam_type": "FAT",
        "module": "Module 4"
    },
    {
        "question": "A processor uses 10 control signals C1 to C10, in various time steps T1 to T5, to implement 4 instructions as shown in a control signal table. Write the expressions that represent the logic required to generate control signals C4 and C5 respectively. Note: I1+I2 at T3 indicates that the control signal is active in time step T3 if the instruction being executed is I1 or I2.",
        "answer": "To derive the boolean expressions for control signals:\n\nThe general form of a control signal expression is:\nCi = Sum of (Ij * Tk) for all instruction-timestep pairs where Ci is active.\n\nFor example, if C4 is active during:\n- Instruction I1 at time step T2\n- Instruction I3 at time step T4\n- Instruction I2 at time step T3\n\nThen: C4 = I1*T2 + I3*T4 + I2*T3\n\nSimilarly for C5, we look at the table to find all (Instruction, Time step) pairs where C5 is active and form the sum-of-products expression.\n\nThe control unit implements these expressions using combinational logic (AND-OR gates). Each AND gate detects a specific instruction-timestep combination, and the OR gate combines all conditions for a given control signal.\n\nThis approach is called Hardwired Control Unit design, where control signals are generated using fixed logic circuits based on the instruction opcode and timing signals.",
        "type": "mixed",
        "topic": "Control Unit Design",
        "subtopic": "Hardwired Control Unit and Control Signal Generation",
        "difficulty": "hard",
        "keywords": [
            "control signals",
            "hardwired control unit",
            "boolean expressions",
            "timing signals",
            "instruction decoding",
            "logic gates"
        ],
        "year": "2025",
        "marks": 10,
        "exam_type": "FAT",
        "module": "Module 4"
    },
    {
        "question": "Draw the flowchart of the non-restoring division algorithm and perform the calculations for dividing 45 by 7. Discuss the algorithm in detail.",
        "answer": "Non-Restoring Division Algorithm:\n\nUnlike restoring division, this algorithm does not restore the partial remainder. Instead, it uses addition in the next step if subtraction made the remainder negative.\n\nFlowchart Steps:\n1. Initialize: A = 0, Q = Dividend (45), M = Divisor (7), Count = n (number of bits)\n2. Shift A-Q left by 1 bit\n3. If A >= 0: A = A - M\n   If A < 0: A = A + M\n4. If A >= 0: Q[0] = 1\n   If A < 0: Q[0] = 0\n5. Count = Count - 1\n6. If Count != 0, go to step 2\n7. If A < 0: A = A + M (final correction)\n8. Quotient = Q, Remainder = A\n\nFor 45/7: 45 in binary = 101101, 7 in binary = 000111\nAfter performing the bit-by-bit operations following the non-restoring algorithm:\nQuotient = 6 (110 in binary), Remainder = 3 (011 in binary)\nVerification: 7 × 6 + 3 = 42 + 3 = 45 ✓\n\nAdvantage: Faster than restoring division since it avoids the restore step, requiring only one addition or subtraction per iteration instead of potentially two.",
        "type": "mixed",
        "topic": "Computer Arithmetic",
        "subtopic": "Non-Restoring Division Algorithm",
        "difficulty": "hard",
        "keywords": [
            "non-restoring division",
            "flowchart",
            "division algorithm",
            "binary division",
            "quotient",
            "remainder"
        ],
        "year": "2025",
        "marks": 10,
        "exam_type": "FAT",
        "module": "Module 2"
    },
    {
        "question": "The contents of the following registers are: a) CS: 4232H b) DS: 6335H c) SS: 2526H d) IP: 1292H e) SP: 1222H f) DI: 6320H g) AX: 5874H h) BX: 7481H. Calculate the physical addresses for Code Segment, Data Segment, and Stack Segment. Consider the data array as: 7654H, 2365H, 9802H, 1234H, 5982H, 0416H.",
        "answer": "In 8086, physical address = Segment Register × 10H + Offset Register\n\n1. Code Segment Physical Address:\n   Physical Address = CS × 10H + IP\n   = 4232H × 10H + 1292H\n   = 42320H + 1292H\n   = 435B2H\n\n2. Data Segment Physical Address:\n   Physical Address = DS × 10H + BX (or DI for string operations)\n   Using BX: = 6335H × 10H + 7481H\n   = 63350H + 7481H\n   = 6A7D1H\n   Using DI: = 6335H × 10H + 6320H\n   = 63350H + 6320H\n   = 69670H\n\n3. Stack Segment Physical Address:\n   Physical Address = SS × 10H + SP\n   = 2526H × 10H + 1222H\n   = 25260H + 1222H\n   = 26482H\n\nFor the data array starting at DS:BX, each element occupies 2 bytes (word). The physical addresses of array elements are calculated by adding successive offsets of 2 to the base address.",
        "type": "numerical",
        "topic": "8086 Architecture",
        "subtopic": "Physical Address Calculation and Memory Segmentation",
        "difficulty": "medium",
        "keywords": [
            "physical address",
            "segment registers",
            "8086 memory",
            "CS",
            "DS",
            "SS",
            "IP",
            "SP",
            "segmentation"
        ],
        "year": "2025",
        "marks": 10,
        "exam_type": "FAT",
        "module": "Module 3"
    },
    {
        "question": "a) Explain the execution cycle of the instruction ADD AX, [2340H] in terms of micro-operations and their associated control signals. b) Assuming a unique control signal for each micro-operation, design a control circuitry for the given instructions using minimum logic gates.",
        "answer": "a) Execution cycle of ADD AX, [2340H]:\n\nFetch Phase:\nT1: MAR <- PC (C1); PC contents transferred to MAR\nT2: MBR <- M[MAR], PC <- PC+1 (C2, C3); Read instruction, increment PC\nT3: IR <- MBR (C4); Instruction loaded to IR, decoded\n\nOperand Fetch Phase:\nT4: MAR <- IR(address) i.e., 2340H (C5); Direct address from instruction loaded to MAR\nT5: MBR <- M[MAR] (C6); Operand read from memory location 2340H\n\nExecute Phase:\nT6: AX <- AX + MBR (C7); ALU adds contents of MBR to AX\nT7: Update flags (CF, ZF, SF, OF, PF, AF) (C8); Flags updated based on result\n\nb) Control Circuitry Design:\nFor each control signal Ci, the boolean expression is derived from the instruction opcode and timing signal. Using AND gates to decode instruction + timing combinations, and OR gates to combine multiple instruction conditions for the same control signal.\n\nExample: C5 = ADD*T4 + SUB*T4 (if both ADD and SUB need MAR load at T4)\n\nThe minimum gate implementation uses a decoder for instruction opcodes, a ring counter for timing signals, and AND-OR logic for each control signal.",
        "type": "mixed",
        "topic": "Control Unit Design",
        "subtopic": "Instruction Execution Cycle and Control Circuitry",
        "difficulty": "hard",
        "keywords": [
            "ADD instruction",
            "micro-operations",
            "control signals",
            "control circuitry",
            "logic gates",
            "execution cycle",
            "8086"
        ],
        "year": "2025",
        "marks": 10,
        "exam_type": "FAT",
        "module": "Module 4"
    },
    {
        "question": "Explain the basic elements of a processor. Describe the micro-operations that the processor performs. Also determine the functions that the control unit must perform to cause the micro-operations to be performed.",
        "answer": "Basic Elements of a Processor:\n\n1. ALU (Arithmetic Logic Unit): Performs arithmetic (add, subtract, multiply, divide) and logical (AND, OR, NOT, XOR) operations on data.\n\n2. Register File: Set of registers for temporary data storage. Includes general purpose registers (AX, BX, CX, DX), special purpose registers (PC, SP, IR, MAR, MBR), and flag register.\n\n3. Control Unit (CU): Generates control signals to coordinate all processor operations. Can be hardwired or microprogrammed.\n\n4. Internal Bus: Data paths connecting ALU, registers, and control unit. Allows data transfer between components.\n\nMicro-operations performed by the processor:\n- Data Transfer: Register-to-register (R1 <- R2), Memory-to-register (R <- M[addr]), Register-to-memory (M[addr] <- R)\n- Arithmetic: Add, Subtract, Increment, Decrement, Complement\n- Logic: AND, OR, XOR, NOT, Shift, Rotate\n- Program Control: Branch, Jump, Call, Return\n\nControl Unit Functions:\n1. Sequencing: Ensures micro-operations execute in correct order based on the instruction being executed\n2. Execution: Generates appropriate control signals at proper timing to activate required data paths, enable registers for read/write, select ALU operation, and control memory access\n3. Interrupt Handling: Responds to external/internal interrupts by saving state and transferring control to interrupt service routine",
        "type": "theory",
        "topic": "Processor Organization",
        "subtopic": "Basic Processor Elements and Control Unit Functions",
        "difficulty": "medium",
        "keywords": [
            "processor elements",
            "ALU",
            "control unit",
            "registers",
            "micro-operations",
            "data transfer",
            "sequencing"
        ],
        "year": "2025",
        "marks": 10,
        "exam_type": "FAT",
        "module": "Module 4"
    }
]
