import argparse

import memory
import cpu

def parse_start_address(value):
    hex_digits = "0123456789ABCDEFabcdef"

    if len(value) != 2 or any(char not in hex_digits for char in value):
        raise argparse.ArgumentTypeError("Start address must be two hexadecimal digits.")

    return int(value, 16)

def format_changed_memory(initial_mem, final_mem):
    changes = []
    for addr in range(256):
        if final_mem[addr] != initial_mem[addr]:
            changes.append(f"[{addr:02X}]={final_mem[addr]:02X}")

    if not changes:
        return "none"
    return " ".join(changes)

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("filename")
    parser.add_argument("--trace", action="store_true")
    parser.add_argument("--start", type=parse_start_address, default=0)

    args = parser.parse_args()

    
    filename = args.filename

    mem = memory.create_memory()
    if memory.load_program(mem, filename):
        initial_memory = mem.copy()
        
        cpu.run(mem, args.start)
        
        
        print("OUTPUT:")
        for output in cpu.output_list:
            print(f"  {output}")

        if args.trace:
            print("TRACE:")
            for line in cpu.trace_list:
                print(f"  {line}")
        
        print("FINAL STATE:")
        print(f"  {cpu.stop_reason} at PC={cpu.stop_pc:02X} after {cpu.steps} steps")

        first_row = " ".join(f"R{i:X}={cpu.registers[i]:02X}" for i in range(8))
        second_row = " ".join(f"R{i:X}={cpu.registers[i]:02X}" for i in range(8, 16))
        
        print(f"  {first_row}")
        print(f"  {second_row}")

        
        changed_str = format_changed_memory(initial_memory, mem)
        print(f"  Changed memory: {changed_str}")


        
        
        

if __name__ == "__main__":
    main()

