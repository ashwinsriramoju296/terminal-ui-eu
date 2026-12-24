"""Export a simple table (list of rows) to CSV.

Upgrade added in fork t10-day04-rich (upstream Textualize/rich, MIT).
"""
import csv
import io
from typing import Iterable, List


def table_to_csv(headers: List[str], rows: Iterable, delimiter: str = ",") -> str:
    """Render headers + rows as a CSV string."""
    buf = io.StringIO()
    writer = csv.writer(buf, delimiter=delimiter)
    writer.writerow(headers)
    for row in rows:
        writer.writerow(row)
    return buf.getvalue()


def write_csv_file(path: str, headers: List[str], rows: Iterable) -> int:
    """Write CSV to file, return number of data rows written."""
    content = table_to_csv(headers, rows)
    with open(path, "w", newline="", encoding="utf-8") as f:
        f.write(content)
    with open(path, encoding="utf-8") as f:
        return sum(1 for _ in f) - 1
