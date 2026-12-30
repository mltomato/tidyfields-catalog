# Can a model number identify a light bulb?

Before joining a supplier price file to a product catalog, count how often a proposed key identifies multiple records. A single price can otherwise overwrite several variants.

Run `python examples/lighting.py` from the repository root with Python 3.10+. The script downloads a public [eight-column extract](https://tidyfields.com/lighting-records.csv) from the [ENERGY STAR dataset](https://data.energystar.gov/d/msj5-kqfv). To work offline, pass a CSV path as the first argument. Columns must include brand_name and model_number. No data is uploaded.

| Key | Distinct keys | Repeated keys | Rows requiring review |
| --- | ---: | ---: | ---: |
| Model number | 336 | 57 | 186 of 465 (40.0%) |
| Brand and model number | 376 | 42 | 131 of 465 (28.2%) |

The script trims outer spaces, preserves case and counts every member of a repeated group. Rows missing a key component are reported separately. The example has no incomplete keys. Its extract SHA256 is `7b5a6be2e54c46a7fa2adc113ec833d722366ab4428a214d559d39c909fac6c6`. The original upstream file has a separate checksum.

Adding brand removes 55 rows from the review queue, but 42 groups still need evidence. Compare base type, lumen output and the manufacturer's variant ID before approving a match. A repeated key alone proves neither a duplicate nor a product defect. Results describe this snapshot only.

[Read the methodology](https://tidyfields.com/research/lighting-data-quality?via=github) · [Request a sample matching review](https://tidyfields.com/sample?source=dev-github&service=distributor-product-data-enrichment)

### Can technical specifications separate repeated models?

Run `python examples/specs.py lighting-records.csv` with [the extract](https://tidyfields.com/lighting-records.csv). All 42 repeated brand/model groups remain shared (131 rows) after adding base, lumens and watts. No five-field key is incomplete. Preserve source IDs before merging.

### What should a human check after matching SKUs?

The following exercises use synthetic rows. Download the CSV from each worked example and compare your import rules with these expected outcomes. The SDK does not infer these industry-specific rules.

| Example | Check before publishing | Expected decision |
| --- | --- | --- |
| [Furniture dimensions](https://tidyfields.com/industries/furniture?via=github#buyer-example) | Does one SKU identify both the assembled product and its cartons? | Use 60 inches for the desk width. Preserve both carton records separately. |
| [Fixture efficacy](https://tidyfields.com/industries/lighting?via=github#buyer-example) | Do the lumens describe delivered output or only the LED source? | Calculate 90 lm/W for FL-40. Leave FL-41 pending. |
| [Tile coverage](https://tidyfields.com/industries/building-materials?via=github#buyer-example) | Are price and coverage expressed per box? | For 242 square feet, round up to 16 boxes of TL-16 or 21 of TL-12. |

Preserve the raw fields alongside derived values so another reviewer can reproduce the decision.
