import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from aggregate_supply import aggregate

def row(**kw):
    base = dict(sku="A", component="Bottle", material="HDPE", state="CA",
                weight_per_unit="100", weight_unit="g", units_sold="10")
    base.update(kw); return base

class TestAggregate(unittest.TestCase):
    def test_grams(self):
        totals, errors = aggregate([(2, row())])
        self.assertEqual(errors, []); self.assertAlmostEqual(totals[("CA", "HDPE")], 1.0)
    def test_lb_conversion_and_grouping(self):
        totals, _ = aggregate([(2, row(weight_per_unit="1", weight_unit="lb", units_sold="2")),
                               (3, row(state="or", material="Cardboard"))])
        self.assertAlmostEqual(totals[("CA", "HDPE")], 0.90718474)
        self.assertAlmostEqual(totals[("OR", "Cardboard")], 1.0)
    def test_bad_rows_reported_with_line(self):
        totals, errors = aggregate([(7, row(weight_unit="stone")), (8, row(units_sold="-1"))])
        self.assertEqual(totals, {}); self.assertEqual(len(errors), 2)
        self.assertIn("line 7", errors[0])

if __name__ == "__main__":
    unittest.main()
