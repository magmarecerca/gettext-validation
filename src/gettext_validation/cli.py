
import argparse
import sys
from pathlib import Path

from gettext_validation.checker import check_directory


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check gettext translation files."
    )
    parser.add_argument("directory", help="Directory containing .po files")
    args = parser.parse_args()

    directory = Path(args.directory)

    print(f"Checking .po files in {directory}...")

    results = check_directory(directory)
    errors = 0

    for result in results:
        print(f"→ {result['filename']}...", end="", flush=True)

        if not result["valid"]:
            print(f"contains syntax errors!\n\t{result['error']}")
            errors += 1
        elif result["missing"] > 0 or result["fuzzy"] > 0:
            print(
                f"contains issues! "
                f"({result['missing']} missing, {result['fuzzy']} fuzzy)"
            )
            errors += 1
        else:
            print("ok")

    print()

    if errors:
        print(
            f"FOUND {errors} ERROR(S) IN THE TRANSLATION FILES. "
            "SEE ABOVE FOR DETAILS."
        )
        return 1

    print("No errors found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
