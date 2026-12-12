
import memory
import float8

registers = [0] * 16
pc = 0
ir = 0
halted = False
steps = 0
output_list = []
trace_list = []
stop_reason = ""
stop_pc = 0
MAX_STEPS = 1000
instruction_note = ""

def fetch(memory_data):
    global pc, ir

    first_byte = memory.read_memory(memory_data, pc)
    second_byte = memory.read_memory(memory_data, (pc + 1) % 256)

    ir = (first_byte << 8) | second_byte
    pc = (pc + 2) % 256

    return ir


def decode(instruction):
    opcode = (instruction >> 12) & 0xF
    r = (instruction >> 8) & 0xF
    x = (instruction >> 4) & 0xF
    y = instruction & 0xF

    return opcode, r, x, y
def disassemble(instruction):
    opcode, r, x, y = decode(instruction)

    if opcode == 1:
        return f"LOAD R{r}, [{(x << 4) | y:02X}]"

    elif opcode == 2:
        return f"LOAD R{r}, #{(x << 4) | y:02X}"

    elif opcode == 3:
        return f"STORE R{r}, [{(x << 4) | y:02X}]"

    elif opcode == 4:
        return f"MOVE R{y}, R{x}"

    elif opcode == 5:
        return f"ADD R{r}, R{x}, R{y}"

    elif opcode == 6:
        return f"FLOAT ADD R{r}, R{x}, R{y}"

    elif opcode == 7:
        return f"OR R{r}, R{x}, R{y}"

    elif opcode == 8:
        return f"AND R{r}, R{x}, R{y}"

    elif opcode == 9:
        return f"XOR R{r}, R{x}, R{y}"

    elif opcode == 10:
        return f"ROTATE R{r}, {y}"

    elif opcode == 11:
        return f"JUMP R{r}, {(x << 4) | y:02X}"

    elif opcode == 12:
        return "HALT"

    elif opcode == 13:
        return f"LOAD R{r}, [R{y}]"

    elif opcode == 14:
        return f"STORE R{r}, [R{y}]"

    elif opcode == 15:
        return f"OUTPUT R{r}, MODE {y}"

    else:
        return "INVALID INSTRUCTION"

def execute(opcode, r, x, y, memory_data):
    global halted, pc, stop_reason, instruction_note

    if opcode in (1, 2, 3, 0xD, 0xE, 0xF):
        memory.execute_memory_io(
            opcode, r, x, y,
            registers, memory_data, output_list
        )

    elif opcode == 4:
        registers[y] = registers[x]


    elif opcode == 5:
        a = registers[x]
        b = registers[y]

        if a >= 128:
            a -= 256

        if b >= 128:
            b -= 256

        result = a + b

        if result < -128 or result > 127:
            instruction_note = "SIGNED OVERFLOW"

        registers[r] = result & 0xFF

    elif opcode == 6:
        try:
            registers[r] = float8.float8_add(registers[x], registers[y])
        except float8.Float8OverflowError:
            print("FLOAT OVERFLOW")
            halted = True
            stop_reason = "FLOAT OVERFLOW"

    elif opcode == 7:
        registers[r] = registers[x] | registers[y]

    elif opcode == 8:
        registers[r] = registers[x] & registers[y]

    elif opcode == 9:
        registers[r] = registers[x] ^ registers[y]

    elif opcode == 10:
        shift = y % 8
        value = registers[r]
        if shift != 0:
            registers[r] = ((value >> shift) | (value << (8 - shift))) & 0xFF

    elif opcode == 11:
        if registers[r] == registers[0]:
            pc = (x << 4) | y

    elif opcode == 12:
        halted = True
        stop_reason = "HALTED"

    elif opcode == 0:
        print(f"INVALID INSTRUCTION at PC={(pc - 2) & 0xFF:02X}")
        halted = True
        stop_reason = "INVALID INSTRUCTION"

def run(memory_data, start_address=0):
    global pc, ir, halted, steps, stop_reason, stop_pc, instruction_note

    registers[:] = [0] * 16

    pc = start_address
    ir = 0
    halted = False
    steps = 0
    output_list.clear()
    trace_list.clear()
    stop_reason = ""
    stop_pc = start_address

    while not halted and steps < MAX_STEPS:
        instruction_pc = pc

        instruction = fetch(memory_data)
        opcode, r, x, y = decode(instruction)

        steps += 1
        old_registers = registers.copy()
        old_memory = memory_data.copy()
        instruction_note = ""
        execute(opcode, r, x, y, memory_data)

        stop_pc = instruction_pc
        changes = []

        for i in range(16):
            if old_registers[i] != registers[i]:
                changes.append(
                    f"R{i:X}: {old_registers[i]:02X} -> {registers[i]:02X}"
                )

        change_text = ", ".join(changes) if changes else "No register changes"
        memory_changes = []

        for i in range(256):
            if old_memory[i] != memory_data[i]:
                memory_changes.append(
                    f"M[{i:02X}]: {old_memory[i]:02X} -> {memory_data[i]:02X}"
                )

        memory_text = ", ".join(memory_changes) if memory_changes else "No memory changes"

        trace_list.append(
    f"STEP={steps} "
    f"PC={instruction_pc:02X} "
    f"IR={instruction:04X} "
    f"{disassemble(instruction)} | "
    f"{change_text} | {memory_text} | {instruction_note}"
)


    if not halted and steps >= MAX_STEPS:
        stop_reason = "STEP LIMIT REACHED"
        stop_pc = pc
        print("STEP LIMIT REACHED")
