import csv
import os
import unittest

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class TestObservatoryDatasets(unittest.TestCase):
    def test_38_provinces_complete(self):
        path = os.path.join(BASE, "data", "indonesia-rice-affordability-index-38prov-2026.csv")
        with open(path, encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 38)
        for r in rows:
            ump = float(r["ump_2026_idr"])
            pov = float(r["poverty_rate_mar2026_pct"])
            bench = float(r["benchmark_price_idr_kg"])
            hh_spend = float(r["hh_4p_rice_spend_idr_mo"])
            ratio = float(r["rice_affordability_ratio_pct"])
            cap = float(r["ump_rice_purchasing_capacity_kg_mo"])
            self.assertGreater(ump, 0)
            self.assertGreater(pov, 0)
            self.assertEqual(hh_spend, round(33.2 * bench))
            self.assertAlmostEqual(ratio, round((hh_spend / ump) * 100, 2), places=2)
            self.assertAlmostEqual(cap, round(ump / bench, 1), places=1)

    def test_fiscal_costing_arithmetic(self):
        path = os.path.join(BASE, "data", "intervention-fiscal-costing-2027.csv")
        with open(path, encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 4)
        total = sum(int(r["annual_fiscal_cost_idr"]) for r in rows)
        self.assertEqual(total, 14365000000000)

    def test_provenance_registry_present(self):
        path = os.path.join(BASE, "data", "source-provenance-registry-2026.csv")
        with open(path, encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertGreaterEqual(len(rows), 8)


    def test_performance_scorecard_present(self):
        path = os.path.join(BASE, "data", "performance-indicators-scorecard-2026.csv")
        with open(path, encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertGreaterEqual(len(rows), 7)


    def test_514_regencies_complete(self):
        path = os.path.join(BASE, "data", "indonesia-514-kabupaten-kota-registry-2026.csv")
        with open(path, encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 514)
        self.assertEqual(len({r["province"] for r in rows}), 38)
        umk_rows = [r for r in rows if r["wage_granularity_flag"] == "District_UMK_2026"]
        self.assertEqual(len(umk_rows), 113)

if __name__ == "__main__":
    unittest.main()
