import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import memory
import cpu

# Create memory
memory_data = memory.create_memory()

# Load the integration program
success = memory.load_program(
    memory_data,
    "tests/memory_io_integration.txt"
)

# Run the CPU
if success:
    cpu.run(memory_data)

    print("R1:", f"{cpu.registers[1]:02X}")
    print("R2:", f"{cpu.registers[2]:02X}")
    print("Memory[80]:", f"{memory.read_memory(memory_data, 0x80):02X}")