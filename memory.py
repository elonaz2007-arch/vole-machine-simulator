def create_memory():
    return [0] * 256

def read_memory(memory, address):
    return memory[address & 0xFF]

def write_memory(memory, address, value):
    memory[address & 0xFF] = value & 0xFF

def execute_memory_io(opcode, r, x, y, registers, memory, output_list):
    pass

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
                        errors.append(f"Line {line_number}: missing ':'")
                        continue
        
                    if line.count(":") != 1:
                        errors.append(f"Line {line_number}: invalid format")
                        continue
        
                    parts = line.split(":")
                    address_text = parts[0].strip()
                    value_text = parts[1].strip()
                    
        
                    if len(address_text) != 2 or any(
                        char not in hex_digits for char in address_text
                    ):
                        errors.append(f"Line {line_number}: invalid address")
                        continue
        
                    address = int(address_text, 16)
        
                    if len(value_text) not in (2, 4) or any(
                        char not in hex_digits for char in value_text
                    ):
                        errors.append(f"Line {line_number}: invalid value")
                        continue
        
                    if len(value_text) == 2:
                        data = int(value_text, 16)
                        pending_writes.append((address, data))
        
                    elif len(value_text) == 4:
                        first_byte = int(value_text[:2], 16)
                        second_byte = int(value_text[2:], 16)
        
                        pending_writes.append((address, first_byte))
                        pending_writes.append((address + 1, second_byte))
        
                if errors:
                    for error in errors:
                        print(error)
        
                    return False
                
                for address, data in pending_writes:
                    write_memory(memory, address, data)
        
                return True
    

    except (FileNotFoundError, IsADirectoryError, UnicodeDecodeError, OSError):
        print("ERROR: File not found")
        return False

