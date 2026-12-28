# TidyFields Catalog for Node.js

Install the supplied tarball with `npm install ./tidyfields-catalog-0.1.0.tgz`. Use an ES module.

```js
import { review } from "tidyfields-catalog";
console.log(review([["SKU","Price"],["001"," 29.00 "],["001","$5"]]));
```

[Interactive example and manual review options](https://tidyfields.com/developers?via=npm)

## Contract

Pass a rectangular text matrix including unique headers and one SKU or Variant SKU column. Maximum 10000 records, 200 columns, 300000 cells. Returns rows and issues with one-based row and column, code and fixed flag. The example flags both IDs as duplicate_sku, fixes outer_spaces and marks check_price. Duplicate detection is case-sensitive after trimming. IDs are preserved. Only headers, title/name, price/regular price/variant price and image src/images have surrounding whitespace removed. Review blanks on continuation rows. The SDK does not escape spreadsheet formulas. Treat all cells as untrusted and export as text. No remote calls, inventory changes or guarantees of successful import.
