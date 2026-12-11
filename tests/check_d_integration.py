import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import memory
import cpu

# Create memory
memory_data = memory.create_memory()

# Load the integration program
program_path = Path(__file__).resolve().parent / "d_cpu_test.txt"

success = memory.load_program(memory_data, str(program_path))

# Run the CPU
if success:
    cpu.run(memory_data)
    print("R2:", f"{cpu.registers[2]:02X}")
    print("R4:", f"{cpu.registers[4]:02X}")
    print("Memory[3F]:", f"{memory.read_memory(memory_data, 0x3F):02X}")
    print("HALTED:", cpu.halted)
    

else:
    print("Program could not be loaded.")