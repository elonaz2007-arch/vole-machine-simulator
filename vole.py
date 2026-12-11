import argparse

import memory
import cpu

def parse_start_address(value):
    hex_digits = "0123456789ABCDEFabcdef"

    if len(value) != 2 or any(char not in hex_digits for char in value):
        raise argparse.ArgumentTypeError("Start address must be two hexadecimal digits.")

    return int(value, 16)
def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("filename")
    parser.add_argument("--start", type=parse_start_address, default=0)

    args = parser.parse_args()

    
    filename = args.filename

    mem = memory.create_memory()
    if memory.load_program(mem, filename):
        cpu.run(mem, args.start)
    

        for output in cpu.output_list:
            print(output)

        print("START:", f"{args.start:02X}")
        print("R1:", f"{cpu.registers[1]:02X}")
        print("HALTED:", cpu.halted)
        print("STEPS:", cpu.steps)
        

if __name__ == "__main__":
    main()

