import cProfile
import functools
import gc
import io
import pstats
import re
import statistics
import sys
import time
from pathlib import Path
import os

from aocd import submit
from aocd.models import Puzzle  # caches inputs and accepted answers on disk

# os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
sys.stdout.reconfigure(encoding="utf-8")  # ✔/✘ crash on cp1252 when output is piped
sys.setrecursionlimit(100000)

DEBUG = True
COPY_TO_CLIPBOARD = False
BENCHMARK_MIN_TIME = 1.0
BENCHMARK_MIN_ITERS = 5
BENCHMARK_WARMUP = 5


def dprint(*args, **kwargs):
    if DEBUG:
        print("\033[90m[DEBUG]\033[0m", *args, **kwargs)


def _extract_number(s: str) -> int | None:
    match = re.search(r'\d+', s)
    return int(match.group()) if match else None


def _prepare(text: str, raw_input: bool):
    """Same parsing for tests and real input: drop blank lines at the ends, keep spaces."""
    text = text.strip("\n")
    return text if raw_input else text.split("\n")


def format_time(seconds: float) -> str:
    """Helper to format time in ns, us, ms, or s."""
    if seconds < 1e-6:
        return f"{seconds * 1e9:.2f}ns"
    elif seconds < 1e-3:
        return f"{seconds * 1e6:.2f}µs"
    elif seconds < 1:
        return f"{seconds * 1e3:.2f}ms"
    else:
        return f"{seconds:.2f}s"


def run_solver(
    part_name: str,
    submit_result: bool = False,
    tests: list[tuple[str, int]] | None = None,
    benchmark: bool = False,
    profile: bool = False,
    raw_input: bool = False,
):
    def decorator(func):
        @functools.wraps(func)
        def wrapper():
            active_tests = [t for t in tests or [] if t[0].strip()]
            if active_tests:
                print("\033[90mRunning Tests...\033[0m")
                all_passed = True
                for i, (test_input, expected) in enumerate(active_tests):
                    t_start = time.perf_counter()
                    t_result = func(_prepare(test_input, raw_input))
                    t_time = time.perf_counter() - t_start
                    if t_result == expected:
                        print(f"  \033[32m✔ Test {i+1} passed\033[0m ({format_time(t_time)})")
                    else:
                        print(f"  \033[31m✘ Test {i+1} failed\033[0m")
                        print(f"    Expected: {expected}")
                        print(f"    Got:      {t_result}")
                        all_passed = False
                if not all_passed:
                    print("\033[91mTests failed. Aborting real run.\033[0m")
                    return None

            script_path = Path(func.__code__.co_filename)
            year = _extract_number(script_path.parent.name)
            day = _extract_number(script_path.stem)
            if not year or not day:
                print(f"\033[91mCould not parse day/year from path: {script_path}\033[0m")
                return None

            try:
                puzzle = Puzzle(year=year, day=day)
                text = puzzle.input_data
            except Exception as e:
                print(f"\033[91mError fetching data with aocd: {e}\033[0m")
                return None

            t0 = time.perf_counter()
            result = func(_prepare(text, raw_input))
            exec_time = time.perf_counter() - t0
            print(f"\033[1;36m{part_name}:\033[0m \033[1;32m{result}\033[0m \033[33m[{format_time(exec_time)}]\033[0m")

            part_id = {"part1": "a", "part2": "b"}.get(func.__name__)
            # aocd saves this file after an accepted submission. Read it directly:
            # puzzle.answered() would fetch the puzzle page on every run until solved.
            answer_path = part_id and getattr(puzzle, f"answer_{part_id}_path")
            submitted = False
            if result is not None and answer_path and answer_path.is_file():
                known = answer_path.read_text(encoding="utf-8").strip()
                if str(result) == known:
                    print("  \033[32m✔ Matches accepted answer\033[0m")
                else:
                    print(f"  \033[31m✘ Accepted answer was {known}\033[0m")
            elif submit_result and result is not None:
                if part_id is None:
                    print(f"\033[91mCannot determine part from function name '{func.__name__}', skipping submission.\033[0m")
                elif input(f"\033[33mSubmit answer '{result}' for Day {day} Part {part_id}? [y/n] \033[0m").lower().startswith('y'):
                    print("\033[90mSubmitting...\033[0m")
                    submit(result, part=part_id, day=day, year=year)
                    submitted = True

            if COPY_TO_CLIPBOARD and not submitted and result is not None:
                import pyperclip
                pyperclip.copy(str(result))
                print("\033[90m(Copied answer to clipboard)\033[0m")

            if benchmark and result is not None:
                print(f"\033[90mRunning benchmark (min {BENCHMARK_MIN_TIME}s)...\033[0m")
                for _ in range(BENCHMARK_WARMUP):
                    func(_prepare(text, raw_input))

                timings = []
                start = time.perf_counter()
                while len(timings) < BENCHMARK_MIN_ITERS or time.perf_counter() - start < BENCHMARK_MIN_TIME:
                    data = _prepare(text, raw_input)  # fresh copy so in-place edits don't leak between runs
                    gc.disable()
                    try:
                        t0 = time.perf_counter()
                        func(data)
                        timings.append(time.perf_counter() - t0)
                    finally:
                        gc.enable()

                stdev = statistics.stdev(timings) if len(timings) > 1 else 0
                print(f"  \033[90mStats ({len(timings)} runs):\033[0m")
                print(f"  \033[94mMean: {format_time(statistics.mean(timings))} ± {format_time(stdev)}\033[0m")
                print(f"  \033[90mMin: {format_time(min(timings))} | Median: {format_time(statistics.median(timings))} | Max: {format_time(max(timings))}\033[0m")

            if profile:
                pr = cProfile.Profile()
                pr.runcall(func, _prepare(text, raw_input))
                s = io.StringIO()
                pstats.Stats(pr, stream=s).sort_stats('cumulative').print_stats(20)
                print(f"\033[90m{s.getvalue()}\033[0m")

            return result
        return wrapper
    return decorator
