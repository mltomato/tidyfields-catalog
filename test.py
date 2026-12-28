import json
import subprocess
import sys
import unittest

sys.path.insert(0, "python")
from tidyfields_catalog import review


class ReviewTests(unittest.TestCase):
    def test_equivalence(self):
        data = [["SKU", "Price", "Name"], ["001", " 3 ", "Lamp"], ["001", "USD", "=X"]]
        result = review(data)
        self.assertEqual(result["rows"][1], ["001", "3", "Lamp"])
        self.assertEqual(data[1][1], " 3 ")
        self.assertEqual([x["code"] for x in result["issues"]],
                         ["duplicate_sku", "outer_spaces", "duplicate_sku", "check_price", "formula_risk"])
        code = 'import {review} from "./node/index.mjs";console.log(JSON.stringify(review(JSON.parse(process.argv[1]))))'
        out = subprocess.check_output(["node", "--input-type=module", "-e", code, json.dumps(data)])
        self.assertEqual(json.loads(out), result)

    def test_invalid_inputs(self):
        for data in ([], [["SKU"], []], [["SKU", "sku"], ["a", "b"]], [["ID"], ["001"]]):
            with self.assertRaises(ValueError):
                review(data)


if __name__ == "__main__":
    unittest.main()
