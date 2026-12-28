<!-- mcp-name: io.github.mltomato/tidyfields-catalog -->

# TidyFields Catalog for Python

Install from this folder with Python 3.10+ using `python -m pip install .`.

```python
from tidyfields_catalog import review
print(review([["SKU","Price"],["001"," 29.00 "],["001","$5"]]))
```

## Local MCP server

Use Python 3.10+ in a virtual environment. Run `python -m pip install .` in this directory. Use the absolute path to that environment's Python in your MCP client.

```json
{"mcpServers":{"tidyfields":{"command":"/absolute/path/to/venv/bin/python","args":["-m","tidyfields_catalog.server"]}}}
```

Call check_catalog for findings (500 records, 100000 characters) or clean_catalog for a draft (100 records, 30000 characters). Example arguments:

```json
{"matrix":[["Variant SKU","Variant Price"],["001"," 24.50 "],["001","USD"]]}
```

The server uses stdio. It takes no filesystem paths, connects to no store and writes no files. Your AI client may send inputs to a model provider. Use synthetic data first. Split batches cannot detect duplicates across batches.

[Interactive example and manual review options](https://tidyfields.com/developers?via=pypi)

## Contract

Pass a rectangular text matrix including unique headers and one SKU or Variant SKU column. Maximum 10000 records, 200 columns, 300000 cells. Returns rows and issues with one-based row and column, code and fixed flag. The example flags both IDs as duplicate_sku, fixes outer_spaces and marks check_price. Duplicate detection is case-sensitive after trimming. IDs are preserved. Only headers, title/name, price/regular price/variant price and image src/images have surrounding whitespace removed. Review blanks on continuation rows. The SDK does not escape spreadsheet formulas. Treat all cells as untrusted and export as text. No remote calls, inventory changes or guarantees of successful import.
