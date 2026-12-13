from pathlib import Path
import difflib
import subprocess
import sys


ROOT = Path(__file__).resolve().parent.parent

TESTS = [
    ("TEST1_FLOAT8.txt", "TEST1_FLOAT8_OUTPUT.txt"),
    ("TEST2_FLOAT8.txt", "TEST2_FLOAT8_OUTPUT.txt"),
    ("TEST1_MEMORY.txt", "TEST1_MEMORY_OUTPUT.txt"),
    ("TEST2.MEMORY.txt", "TEST2_MEMORY_OUTPUT.txt"),
    ("TEST1_CPU_LOGIC.txt", "TEST1_CPU_LOGIC_OUTPUT.txt"),
    ("TEST2_CPU_ROTATE.txt", "TEST2_CPU_ROTATE_OUTPUT.txt"),
]


def normalize(text):
    return text.replace("\r\n", "\n").rstrip("\n")


def main():
    failed = False

    for program_name, expected_name in TESTS:
        program = ROOT / "tests" / program_name
        expected_file = ROOT / "tests" / expected_name

        if not program.exists() or not expected_file.exists():
            print(f"FAIL: Dosya bulunamadı: {program_name} veya {expected_name}")
            failed = True
            continue

        result = subprocess.run(
            [sys.executable, str(ROOT / "vole.py"), str(program), "--trace"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )

        actual = normalize(result.stdout)
        expected = normalize(expected_file.read_text(encoding="utf-8-sig"))

        if result.returncode == 0 and actual == expected:
            print(f"PASS: {program_name}")
        else:
            print(f"FAIL: {program_name}")
            failed = True

            difference = difflib.unified_diff(
                expected.splitlines(),
                actual.splitlines(),
                fromfile=expected_name,
                tofile="gerçek çıktı",
                lineterm="",
            )
            print("\n".join(difference))

            if result.stderr:
                print(result.stderr)

    if failed:
        print("Bazı testler başarısız.")
        return 1

    print("Altı test de başarılı.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())