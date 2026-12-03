import argparse
import csv
from pathlib import Path


from itertools import combinations

DESCRIPTION = "Flag Search Console queries with multiple URLs above 20% impression share."


def analyze(args):
    by_query = {}
    for row in read_rows(args.input, "query,page,clicks,impressions"):
        pages = by_query.setdefault(row["query"], {})
        page = row["page"]
        counts = int(row["clicks"]), int(row["impressions"])
        if min(counts) < 0:
            raise ValueError("negative count")
        if counts[0] > counts[1]:
            raise ValueError(f"clicks exceed impressions for {page}")
        if page in pages:
            raise ValueError(f"duplicate query/page row: {row['query']} / {page}")
        pages[page] = counts
    lines = ["Search Console URL split candidates"]
    for query, pages in sorted(by_query.items()):
        denominator = sum(impressions for _, impressions in pages.values())
        eligible = [page for page in sorted(pages) if denominator and pages[page][1] * 5 >= denominator]
        for left, right in combinations(eligible, 2):
            a_clicks, a_impressions = pages[left]
            b_clicks, b_impressions = pages[right]
            lines.append(
                f"{query} | {left} | {right} | {a_clicks} clicks / {a_impressions} impressions | "
                f"{b_clicks} clicks / {b_impressions} impressions | query rows: {denominator} impressions"
            )
    if len(lines) == 1:
        lines.append("No URL pairs reach the impression-share screen.")
    return lines


def read_rows(path, fields):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != fields.split(","):
            raise ValueError(f"expected columns: {fields}")
        rows = list(reader)
    if not rows or any(None in row or not all(row.values()) for row in rows):
        raise ValueError("CSV has no data or contains incomplete rows")
    return rows


def main():
    parser = argparse.ArgumentParser(description=DESCRIPTION)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        lines = analyze(args)
    except (OSError, ValueError, ArithmeticError) as error:
        parser.exit(2, f"Input error: {error}\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
