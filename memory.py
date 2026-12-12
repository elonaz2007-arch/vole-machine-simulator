from float8 import decode_float8
def create_memory():
    return [0] * 256

def read_memory(memory, address):
    return memory[address & 0xFF]

def write_memory(memory, address, value):
    memory[address & 0xFF] = value & 0xFF

def execute_memory_io(opcode, r, x, y, registers, memory, output_list):
    
    if opcode == 1:
        address = (x << 4) | y
        value = read_memory(memory, address)
        registers[r] = value
    elif opcode == 2:
        value = (x << 4) | y
        registers[r] = value
    elif opcode == 3:
        address = (x << 4) | y
        value = registers[r]
        write_memory(memory, address, value)
    elif opcode == 0xD:
        address = registers[y]
        value = read_memory(memory, address)
        registers[r] = value
    elif opcode == 0xE:
        address = registers[y]
        value = registers[r]
        write_memory(memory, address, value)
    elif opcode == 0xF:
        value = registers[r]

        if y == 0:
            output_list.append(f"{value:02X}")
        

        elif y == 1:
            signed_val = value - 256 if value >= 128 else value
            output_list.append(str(signed_val))
        

        elif y == 2:
            output_list.append(chr(value))
        

        elif y == 3:
            output_list.append(str(decode_float8(value)))

        
        



def load_program(memory, filename):
    errors = []
    pending_writes = []
    hex_digits = "0123456789ABCDEFabcdef"
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.split(";")[0]
                line = line.strip()
        
                if line == "":
                    continue
        
                if ":" not in line:
                    errors.append(f"Line {line_number}: missing ':' in '{line}'")
                    continue
        
                if line.count(":") != 1:
                    errors.append(f"Line {line_number}: invalid format in '{line}'")
                    continue
        
                parts = line.split(":")
                address_text = parts[0].strip()
                value_text = parts[1].strip()
                    
        
                if len(address_text) != 2 or any(
                    char not in hex_digits for char in address_text
                ):
                    errors.append(f"Line {line_number}: invalid address in '{line}'")
                    continue
        
                address = int(address_text, 16)
        
                if len(value_text) not in (2, 4) or any(
                    char not in hex_digits for char in value_text
                ):
                    errors.append(f"Line {line_number}: invalid hex value '{line}'")
                    continue
        
                if len(value_text) == 2:
                    data = int(value_text, 16)
                    pending_writes.append((address, data))

                elif address == 0xFF:
                    errors.append(
                        f"Line {line_number}: instruction out of bounds in '{line}'"
                    )
                    continue

                else:
                    first_byte = int(value_text[:2], 16)
                    second_byte = int(value_text[2:], 16)

                    pending_writes.append((address, first_byte))
                    pending_writes.append((address + 1, second_byte))
        
            if errors:
                print("LOAD ERRORS:")
                for error in errors:
                    print(f"  {error}")
                print(f"{len(errors)} error(s) found. Program not run.")
                return False
                
            for address, data in pending_writes:
                write_memory(memory, address, data)
        
            return True
    


    except FileNotFoundError:
        print("ERROR: File not found")
        return False

    except IsADirectoryError:
        print("ERROR: Path is a directory")
        return False

    except UnicodeDecodeError:
        print("ERROR: Cannot decode file")
        return False

    except OSError:
        print("ERROR: Cannot read file")
        return False

