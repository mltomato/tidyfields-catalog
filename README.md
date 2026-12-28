# TidyFields Catalog

Check a supplier spreadsheet before importing products into Shopify or WooCommerce. The Python and Node.js libraries take a matrix of strings and return a draft and a list of findings. An optional local MCP server exposes the Python implementation.

[Live SDK example](https://tidyfields.com/developers?via=github) · [Try the browser tool](https://tidyfields.com/tools/product-import-repair?via=github) · [Get sample CSV layouts](https://tidyfields.com/template-market)

## Example · Matching supplier prices to 465 lighting records

Model number alone leaves 186 rows with ambiguous matches. Adding brand reduces that to 131. [Reproduce the analysis with Python](examples/README.md) before choosing an import key.

## Install a published release

| Runtime | Install or run |
| --- | --- |
| [Python](https://pypi.org/project/tidyfields-catalog/) | `python -m pip install tidyfields-catalog==0.1.1` |
| [Node.js](https://www.npmjs.com/package/tidyfields-catalog) | `npm install tidyfields-catalog@0.1.0` |
| [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.mltomato%2Ftidyfields-catalog/versions/latest) | `uvx tidyfields-catalog@0.1.1` |

For supplier files with conflicting identifiers, [request a reviewed sample](https://tidyfields.com/sample?source=dev-github&service=ecommerce-product-data-entry) or [ask for a written quote](https://tidyfields.com/contact?source=dev-github&service=ecommerce-product-data-entry). Keep customer files out of GitHub issues.

## Run from a checkout

From the repository root, with Node 18+ or Python 3.10+:

```sh
node --input-type=module -e 'import {review} from "./node/index.mjs"; console.log(review([["SKU","Price"],["001"," 3 "],["001","USD"]]))'
```

```sh
python -m pip install ./python
python -c 'from tidyfields_catalog import review; print(review([["SKU","Price"],["001"," 3 "],["001","USD"]]))'
```

Both records keep the identifier 001 and receive a duplicate warning. The first price becomes 3. The second stays USD for a human to verify. The header counts as row 1.

## Choose an integration

- [Python and MCP setup](python/README.md) covers local stdio configuration for check_catalog and clean_catalog.
- [Node.js](node/README.md) uses ECMAScript modules. Run npm pack inside node to build the tarball.
- Run python test.py from the repository root with both runtimes installed to compare their outputs.

IDs are case-sensitive. Verify continuation rows, currencies and units manually. Formula warnings do not sanitize spreadsheet exports. Never use private supplier data in public issues.

## MCP distribution

Starting with Python 0.1.1 the server dependency is included. Run `python -m pip install ./python` and configure the client to start `tidyfields-catalog` over stdio. The Node library remains independent.

## Downloads and license

Get the wheel, source distribution and npm tarball from [GitHub Releases](https://github.com/mltomato/tidyfields-catalog/releases). For the v0.1.0 wheel only, to run the MCP server, use `python -m pip install "./tidyfields_catalog-0.1.0-py3-none-any.whl[mcp]"` in your virtual environment.

Released under the [MIT License](LICENSE).
