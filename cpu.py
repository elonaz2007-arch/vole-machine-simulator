
import memory

registers = [0] * 16
pc = 0
ir = 0
halted = False
steps = 0
output_list = []
MAX_STEPS = 1000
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
def execute(opcode, r, x, y, memory_data):
    global halted

    if opcode == 4:
        registers[y] = registers[x]

    elif opcode == 5:
        result = registers[x] + registers[y]
        registers[r] = result & 0xFF

    elif opcode == 7:
        registers[r] = registers[x] | registers[y]

    elif opcode == 8:
        registers[r] = registers[x] & registers[y]

    elif opcode == 9:
        registers[r] = registers[x] ^ registers[y]

    elif opcode == 12:
        halted = True

    elif opcode == 0:
        print(f"INVALID INSTRUCTION at PC={(pc - 2) & 0xFF:02X}")
        halted = True


def run(memory_data):
    global pc, ir, halted, steps

    registers[:] = [0] * 16
    pc = 0
    ir = 0
    halted = False
    steps = 0
    output_list.clear()

    while not halted and steps < MAX_STEPS:
        instruction = fetch(memory_data)
        opcode, r, x, y = decode(instruction)

        steps += 1
        execute(opcode, r, x, y, memory_data)

    if not halted and steps >= MAX_STEPS:
        print("STEP LIMIT REACHED")