"""Check website availability and response time."""

import argparse
import json
import sys
import time
from pathlib import Path

import requests


SITES_FILE = Path(__file__).with_name("sites.txt")
TIMEOUT_SECONDS = 5


def load_sites(file_path: Path) -> list[str]:
    """Read URLs from a text file, ignoring blank lines and comments."""
    if not file_path.exists():
        raise FileNotFoundError(f"Website list not found: {file_path}")

    sites = []
    for line in file_path.read_text(encoding="utf-8").splitlines():
        url = line.strip()
        if url and not url.startswith("#"):
            sites.append(url)
    return sites


def check_site(url: str) -> dict:
    """Check one URL and return its status, HTTP code, and response time."""
    start_time = time.perf_counter()

    try:
        response = requests.get(url, timeout=TIMEOUT_SECONDS)
        elapsed_ms = (time.perf_counter() - start_time) * 1000
        status_code = response.status_code
        is_up = status_code < 400

        return {
            "site": url,
            "status": "UP" if is_up else "DOWN",
            "status_code": status_code,
            "response_time_ms": round(elapsed_ms, 2),
            "error": None,
        }

    except requests.exceptions.RequestException as error:
        elapsed_ms = (time.perf_counter() - start_time) * 1000
        return {
            "site": url,
            "status": "DOWN",
            "status_code": None,
            "response_time_ms": round(elapsed_ms, 2),
            "error": str(error),
        }


def print_table(results: list[dict]) -> None:
    """Print results in a readable table."""
    headers = ("WEBSITE", "STATUS", "HTTP", "TIME (ms)")
    rows = []

    for result in results:
        http_code = str(result["status_code"]) if result["status_code"] is not None else "-"
        rows.append(
            (
                result["site"],
                result["status"],
                http_code,
                f'{result["response_time_ms"]:.2f}',
            )
        )

    widths = [
        max(len(headers[index]), *(len(row[index]) for row in rows))
        for index in range(len(headers))
    ]
    separator = "+-" + "-+-".join("-" * width for width in widths) + "-+"

    print(separator)
    print("| " + " | ".join(headers[index].ljust(widths[index]) for index in range(4)) + " |")
    print(separator)
    for row in rows:
        print("| " + " | ".join(row[index].ljust(widths[index]) for index in range(4)) + " |")
    print(separator)

    for result in results:
        if result["error"]:
            print(f'Error for {result["site"]}: {result["error"]}')


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check whether websites are reachable and measure response time."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="print results as JSON instead of a table",
    )
    args = parser.parse_args()

    try:
        sites = load_sites(SITES_FILE)
    except (OSError, UnicodeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    if not sites:
        print(f"Error: no website URLs found in {SITES_FILE}", file=sys.stderr)
        return 1

    results = [check_site(site) for site in sites]

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print_table(results)

    # Exit with 1 if any site is DOWN; otherwise exit with 0.
    return 1 if any(result["status"] == "DOWN" for result in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
