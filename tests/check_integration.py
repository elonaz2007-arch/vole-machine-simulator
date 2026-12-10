import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import memory
import cpu

# Create memory
memory_data = memory.create_memory()

# Load the integration program
program_path = Path(__file__).resolve().parent / "test_5_plus_7.txt"

success = memory.load_program(memory_data, str(program_path))

# Run the CPU
if success:
    cpu.run(memory_data)
    print("R0:", f"{cpu.registers[0]:02X}")
    print("R1:", f"{cpu.registers[1]:02X}")
    print("R2:", f"{cpu.registers[2]:02X}")
    print("Memory[80]:", f"{memory.read_memory(memory_data, 0x80):02X}")
    print("HALTED:", cpu.halted)

else:
    print("Program could not be loaded.")