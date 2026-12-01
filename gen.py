import subprocess
import sys
from pathlib import Path

TEMPLATE = """from utils import run_solver, dprint

TEST_INPUT = r''''''
TEST_OUTPUT1 = 0
TEST_OUTPUT2 = 0

def process_data(d: list[str]):
    return d

@run_solver("Part 1", submit_result=False, tests=[(TEST_INPUT, TEST_OUTPUT1)])
def part1(d: list[str]) -> int:
    data = process_data(d)
    return None

@run_solver("Part 2", submit_result=False, tests=[(TEST_INPUT, TEST_OUTPUT2)])
def part2(d: list[str]) -> int:
    data = process_data(d)
    return None

if __name__ == '__main__':
    part1()
    part2()
"""

here = Path(__file__).parent
# Default: the day after the highest existing qNN.py (works before unlock, any timezone).
day = int(sys.argv[1]) if len(sys.argv) > 1 else max((int(p.stem[1:]) for p in here.glob("q[0-9][0-9].py")), default=0) + 1
path = here / f"q{day:02d}.py"
with open(path, "x") as f:  # "x" raises FileExistsError instead of overwriting
    f.write(TEMPLATE)
print(f"Created {path.name}")
subprocess.run(["code", str(path)], shell=True)
