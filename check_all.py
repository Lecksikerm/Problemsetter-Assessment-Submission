import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
TEST_DIR = ROOT / "test_cases"


def normalize(text: str) -> str:
    return "\n".join(line.rstrip("\r") for line in text.strip().split("\n"))


def run_prog(py_file: Path, input_bytes: bytes) -> str:
    out = subprocess.check_output([sys.executable, str(py_file)], input=input_bytes)
    return normalize(out.decode())


def main() -> None:
    tests = sorted(TEST_DIR.glob("*.in"), key=lambda p: int(p.stem))
    if not tests:
        print("No tests found in test_cases/")
        sys.exit(1)

    expected = {
        tin.stem: normalize((TEST_DIR / f"{tin.stem}.out").read_text(encoding="utf-8"))
        for tin in tests
    }

    # 1) Validate official solution.
    solution = ROOT / "solution.py"
    sol_ok = True
    for tin in tests:
        got = run_prog(solution, tin.read_bytes())
        exp = expected[tin.stem]
        if got != exp:
            sol_ok = False
            print(f"[FAIL] solution.py on {tin.name}")
    print("[OK] solution.py passed all tests" if sol_ok else "[BAD] solution.py failed")

    # 2) Ensure each Qwen attempt fails at least one test.
    qwen_runs = [
        ROOT / "qwen" / "run_01.py",
        ROOT / "qwen" / "run_02.py",
        ROOT / "qwen" / "run_03.py",
    ]

    qwen_policy_ok = True
    for run in qwen_runs:
        mismatches = 0
        for tin in tests:
            got = run_prog(run, tin.read_bytes())
            if got != expected[tin.stem]:
                mismatches += 1
        if mismatches == 0:
            qwen_policy_ok = False
            print(f"[BAD] {run.name} passed all tests (needs to fail at least one)")
        else:
            print(f"[OK] {run.name} fails {mismatches}/{len(tests)} tests")

    if sol_ok and qwen_policy_ok:
        print("\nOverall: PASS")
        sys.exit(0)

    print("\nOverall: FAIL")
    sys.exit(1)


if __name__ == "__main__":
    main()
