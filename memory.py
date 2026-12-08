def create_memory():
    return [0] * 256

def read_memory(memory, address):
    return memory[address & 0xFF]

def write_memory(memory, address, value):
    memory[address & 0xFF] = value & 0xFF

def execute_memory_io(opcode, r, x, y, registers, memory, output_list):
    pass