import unittest
from rfq import normalize

def row(**changes):
    return {"line_id": "1", "description": "Steel bracket", "quantity": "2.5", "unit": "pcs"} | changes

class RFQTests(unittest.TestCase):
    def test_normalizes_unit_and_preserves_quantity(self):
        report = normalize([row()])
        self.assertEqual(report["errors"], [])
        self.assertEqual(report["items"][0]["unit"], "each")
        self.assertEqual(report["items"][0]["quantity"], "2.5")

    def test_invalid_quantities(self):
        for quantity in ("0", "-1", "NaN", "Infinity", "bad", ""):
            with self.subTest(quantity=quantity):
                self.assertEqual(len(normalize([row(quantity=quantity)])["errors"]), 1)

    def test_duplicate_line(self):
        self.assertEqual(len(normalize([row(), row()])["errors"]), 1)

    def test_missing_fields(self):
        self.assertEqual(len(normalize([{}])["errors"][0]["errors"]), 4)

    def test_unknown_unit(self):
        self.assertEqual(len(normalize([row(unit="box")])["errors"]), 1)

if __name__ == "__main__":
    unittest.main()
