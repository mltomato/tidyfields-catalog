"""Review a text matrix including headers. No network or filesystem access."""
import re
from collections import Counter


def review(matrix: list[list[str]]) -> dict:
    if (not isinstance(matrix, list) or not 2 <= len(matrix) <= 10001
            or not isinstance(matrix[0], list) or not 1 <= len(matrix[0]) <= 200
            or len(matrix) * len(matrix[0]) > 300000
            or any(not isinstance(r, list) or len(r) != len(matrix[0])
                   or any(not isinstance(v, str) for v in r) for r in matrix)):
        raise ValueError("Use 1–10,000 equal-width text records and a header, up to 200 columns and 300,000 cells.")
    rows = [r.copy() for r in matrix]
    issues = []

    def flag(i, j, code, fixed=False):
        issues.append(dict(row=i+1, column=j+1, code=code, fixed=fixed))

    for j, value in enumerate(rows[0]):
        if value.strip() != value:
            flag(0, j, "header_spaces", True)
            rows[0][j] = value.strip()
    keys = [v.lower() for v in rows[0]]
    if "" in keys or len(set(keys)) != len(keys):
        raise ValueError("Use unique, nonempty column names.")
    ids = [j for j, k in enumerate(keys) if k in ("sku", "variant sku")]
    if len(ids) != 1:
        raise ValueError("Include exactly one SKU or Variant SKU column.")
    sku = ids[0]
    counts = Counter(r[sku].strip() for r in rows[1:])
    names = {"name", "title"}
    prices = {"regular price", "price", "variant price"}
    images = {"image src", "images"}
    trim = names | prices | images
    for i, row in enumerate(rows[1:], 1):
        for j, raw in enumerate(row):
            k, v = keys[j], raw.strip()
            if j == sku:
                if not v:
                    flag(i, j, "missing_sku")
                elif counts[v] > 1:
                    flag(i, j, "duplicate_sku")
                if v != raw:
                    flag(i, j, "sku_spaces")
            if k in trim and v != raw:
                row[j] = v
                flag(i, j, "outer_spaces", True)
            if k in names and not v:
                flag(i, j, "check_title")
            if k in prices and not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", v):
                flag(i, j, "check_price")
            if k in images and v and any(not re.fullmatch(r"https?://[^\s/]+(?:/\S*)?", u, re.I)
                                         for u in re.split(r",\s*", v)):
                flag(i, j, "check_image")
            if v.startswith(("=", "+", "@", "-")):
                flag(i, j, "formula_risk")
    return {"rows": rows, "issues": issues}
