"""Audit the public eight-column extract or a local CSV with matching headers."""
import csv
import io
import sys
import hashlib
from collections import Counter
from pathlib import Path
from urllib.request import urlopen


def summarize(rows, fields):
    keys = [tuple(row[field].strip() for field in fields) for row in rows]
    counts = Counter(key for key in keys if all(key))
    shared = [size for size in counts.values() if size > 1]
    return len(counts), len(shared), sum(shared), len(rows) - sum(counts.values())


if __name__ == "__main__":
    if len(sys.argv) > 1:
        data = Path(sys.argv[1]).read_bytes()
    else:
        with urlopen("https://tidyfields.com/lighting-records.csv", timeout=20) as response:
            data = response.read()
    rows = list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))
    print("Extract SHA256", hashlib.sha256(data).hexdigest())
    print("Rows", len(rows))
    print("Fields | distinct keys | repeated keys | affected rows | incomplete rows")
    for fields in [("model_number",), ("brand_name", "model_number")]:
        print("+".join(fields), *summarize(rows, fields), sep=" | ")
