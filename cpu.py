
import memory
import float8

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
    global halted, pc

    if opcode in (1, 2, 3, 0xD, 0xE, 0xF):
        memory.execute_memory_io(
            opcode, r, x, y,
            registers, memory_data, output_list
        )

    elif opcode == 4:
        registers[y] = registers[x]

    
    elif opcode == 5:
        result = registers[x] + registers[y]
        registers[r] = result & 0xFF

    elif opcode == 6:
        try:
            registers[r] = float8.float8_add(registers[x], registers[y])
        except float8.Float8OverflowError:
            print("FLOAT OVERFLOW")
            halted = True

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

    elif opcode == 0:
        print(f"INVALID INSTRUCTION at PC={(pc - 2) & 0xFF:02X}")
        halted = True


def run(memory_data, start_address=0):
    global pc, ir, halted, steps

    registers[:] = [0] * 16

    pc = start_address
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
