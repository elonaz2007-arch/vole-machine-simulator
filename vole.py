import sys
import memory
import cpu

def main():
    # Komut satırından dosya verilmezse tests/halt_test.txt dosyasını kullan
    filename = sys.argv[1] if len(sys.argv) > 1 else "tests/halt_test.txt"

    mem = memory.create_memory()
    if memory.load_program(mem, filename):
        cpu.run(mem)  # Arkadaşının cpu.py içindeki fonksiyon adı neyse onu yaz

if __name__ == "__main__":
    main()