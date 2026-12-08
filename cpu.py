import memory
registers = [0] * 16
pc = 0
ir = 0
halted = False
steps = 0
def fetch():
    global pc, ir
    first_byte = memory.read_memory(pc)
    second_byte = memory.read_memory((pc + 1) % 256)
    ir = (first_byte << 8) | second_byte
    pc = (pc + 2) % 256
    return ir