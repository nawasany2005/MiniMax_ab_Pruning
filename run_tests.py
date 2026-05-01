import argparse
import subprocess
from pathlib import Path


TEST_CASES = sorted(case_path.stem for case_path in Path("test_cases").glob("test_case_*.json"))
PYTHON_EXE = r"python"


def parse_abpruning_output(output_text):
    lines = output_text.strip().splitlines()
    if len(lines) < 2:
        return None, None
    if lines[0].startswith("root value: ") and lines[1] == "removed nodes:":
        root_value = lines[0]
        removed_nodes = sorted(lines[2:])
        return root_value, removed_nodes
    return None, None


def parse_minimax_output(output_text):
    lines = output_text.strip().splitlines()
    if not lines or lines[0] != "node values:":
        return None

    node_values = {}
    for line in lines[1:]:
        if ": " not in line:
            return None
        node_name, value = line.split(": ", 1)
        node_values[node_name] = value

    return node_values


def get_mode_config(mode):
    if mode == "minimax":
        return {
            "script": "minimax.py",
            "solution_suffix": "minimax_solution.txt",
        }
    return {
        "script": "abpruning.py",
        "solution_suffix": "abpruning_solution.txt",
    }


def compare_outputs(mode, actual_output, expected_output):
    if mode == "minimax":
        actual_values = parse_minimax_output(actual_output)
        expected_values = parse_minimax_output(expected_output)
        return (
            actual_values is not None
            and expected_values is not None
            and actual_values == expected_values
        )

    actual_root_value, actual_removed_nodes = parse_abpruning_output(actual_output)
    expected_root_value, expected_removed_nodes = parse_abpruning_output(expected_output)
    return (
        actual_root_value is not None
        and expected_root_value is not None
        and actual_root_value == expected_root_value
        and actual_removed_nodes == expected_removed_nodes
    )


def run_case(case_name, mode):
    config = get_mode_config(mode)
    solution_path = Path("test_cases") / f"{case_name}_{config['solution_suffix']}"
    command = f"{PYTHON_EXE} {config['script']} test_cases/{case_name}.json"
    result = subprocess.run(
        [PYTHON_EXE, config["script"], f"test_cases/{case_name}.json"],
        capture_output=True,
        text=True,
        check=False,
    )

    actual_output = result.stdout.strip()
    expected_output = solution_path.read_text(encoding="utf-8").strip()
    passed = result.returncode == 0 and compare_outputs(mode, actual_output, expected_output)

    print(f"Running ({mode}): {case_name}")
    print(command)
    print("Your output:")
    print(actual_output)
    print()
    print("Reference output:")
    print(expected_output)

    if passed:
        print(f"{case_name} passed")
    else:
        print(f"{case_name} failed")
        if result.stderr.strip():
            print("stderr:")
            print(result.stderr.strip())

    print()
    return passed


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--mode",
        choices=["minimax", "abpruning"],
        required=True,
        help="Choose which set of reference outputs to evaluate against.",
    )
    args = parser.parse_args()

    passed_count = 0

    for case_name in TEST_CASES:
        if run_case(case_name, args.mode):
            passed_count += 1

    total = len(TEST_CASES)
    print(f"Summary: {passed_count}/{total} test cases passed")

    if passed_count != total:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
