import argparse
import importlib
import shutil
from api.get_input import get_input
from pathlib import Path
from utils.solution import Solution

DAYS_DIR = Path("days")
INPUTS_DIR = Path("inputs")
BOILERPLATE = Path("utils/boilerplate.py")

def create_day(day: int) -> bool:
    day_file = DAYS_DIR / f"day_{day:02}.py"
    if day_file.is_file():
        print(f"{day_file} exists, not creating")
    else:
        shutil.copyfile(BOILERPLATE, day_file)
        print(f"Created {day_file} with boilerplate")

    input_file = INPUTS_DIR / f"day_{day:02}"
    if input_file.is_file():
        print(f"{input_file} exists, not creating")
    else:
        print(f"Fetching input...")
        input_str = get_input(day, 2026)
        if input_str:
            input_file.write_text(input_str, encoding="utf-8")
            print(f"Created {input_file}")
        else:
            print("Failed to get input for day {day}")

def run_day(day: int) -> bool:
    if not 1 <= day <= 12:
        print(f"Day must be between 1 and 12")
        return False

    module_name = f"days.day_{day:02}"
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError as e:
        if e.name == module_name:
            print(f"Day {day} is not implemented yet")
            return False
        raise

    if not callable(getattr(module, "solve", None)):
        print(f"day_{day:02}.py must implement solve(input_data)")
        return False
    spec = importlib.import_module(f"days.day_{day:02}")
    input_data = INPUTS_DIR / f"day_{day:02}"

    if not input_data.is_file():
        print(f"inputs/day_{day:02} is missing")
        return False

    input_text = input_data.read_text()
    if not input_text:
        print(f"inputs/day_{day:02} is empty")
        return False

    # try:
    #     result = module.solve(input_text)
    # except Exception as e:
    #     print(f"Error running day {day}: {e}")
    #     return False

    result = module.solve(input_text)
    if not isinstance(result, Solution):
        print(f"{module_name}.solve() must return Solution")
        return False

    print(f"=========DAY {day:02}==========")
    print(f"Part 1: {result.part_1}")
    if result.part_2 != None:
        print(f"Part 2: {result.part_2}")
    print("\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")

    # run day
    run_parser = subparsers.add_parser("run")
    run_parser.add_argument("day", type=int, nargs="?")

    # create
    create_parser = subparsers.add_parser("create")
    create_parser.add_argument("day", type=int, nargs="?")

    args = parser.parse_args()
    if args.command == "run":
        if args.day:
            run_day(args.day)
        else:
            for i in range(1, 13):
                run_day(i)
    elif args.command == "create":
        if args.day:
            create_day(args.day)
        else:
            print("Create needs a day input")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
