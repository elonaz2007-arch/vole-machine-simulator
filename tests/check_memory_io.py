import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from memory import (
    create_memory,
    read_memory,
    write_memory,
    execute_memory_io
)

# Test 1: Opcode 1
memory = create_memory()
registers = [0] * 16
output_list = []

# Test için belleğe başlangıç değeri koyuyoruz.
write_memory(memory, 0x80, 0x3C)

# 1 numaralı komutu çalıştırıyoruz.
execute_memory_io(1, 2, 0x8, 0x0, registers, memory, output_list)

# R2 değerini kontrol ediyoruz.
print("Opcode 1 - R2:", f"{registers[2]:02X}")

# Test 2: Opcode 2
memory = create_memory()
registers = [0] * 16
output_list = []

execute_memory_io(2, 1, 0x2, 0xA, registers, memory, output_list)

print("Opcode 2 - R1:", f"{registers[1]:02X}")

# Test 3: Opcode 3
memory = create_memory()
registers = [0] * 16
output_list = []

# R3 yazmacına başlangıç değeri koyuyoruz.
registers[3] = 0x45

# R3 değerini 80 adresine kaydediyoruz.
execute_memory_io(3, 3, 0x8, 0x0, registers, memory, output_list)

print("Opcode 3 - Memory[80]:", f"{memory[0x80]:02X}")

# Test D: Indirect LOAD

memory = create_memory()
registers = [0] * 16
output_list = []

registers[4] = 0x80
write_memory(memory, 0x80, 0x5A)
execute_memory_io(
    0xD, 2, 0, 4,
    registers, memory, output_list
)
print("Opcode D - R2:", f"{registers[2]:02X}")
print("Opcode D - R4:", f"{registers[4]:02X}")
print("Memory[80]:", f"{read_memory(memory, 0x80):02X}")

# Test E: Indirect STORE

memory = create_memory()
registers = [0] * 16
output_list = []
registers[4] = 0x90
registers[3] = 0xA5
execute_memory_io(
    0xE, 3, 0, 4,
    registers, memory, output_list
)
print("Opcode E - Memory[90]:", f"{memory[0x90]:02X}")
print("Opcode E - R3:", f"{registers[3]:02X}")
print("Opcode E - R4:", f"{registers[4]:02X}")

# Test F: OUTPUT
memory = create_memory()
registers = [0] * 16
output_list = []
registers[1] = 0x2A
execute_memory_io(
    0xF, 1, 0, 0,
    registers, memory, output_list
)
print("F HEX:", output_list[-1])

# Test F: Signed Decimal

memory = create_memory()
registers = [0] * 16
output_list = []
registers[2] = 0x05
execute_memory_io(
    0xF, 2, 0, 1,
    registers, memory, output_list
)
print("F SIGNED:", output_list[-1])
registers[2] = 0xFF
execute_memory_io(
    0xF, 2, 0, 1,
    registers, memory, output_list
)
print("F SIGNED:", output_list[-1])

# Test F: ASCII

memory = create_memory()
registers = [0] * 16
output_list = []
registers[3] = 0x41
execute_memory_io(
    0xF, 3, 0, 2,
    registers, memory, output_list
)
print("F ASCII:", repr(output_list[-1]))

# Test F: Float8

memory = create_memory()
registers = [0] * 16
output_list = []
registers[4] = 0x48
execute_memory_io(
    0xF, 4, 0, 3,
    registers, memory, output_list
)
print("F FLOAT:", output_list[-1])