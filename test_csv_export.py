"""Unit tests for csv_export.py (run with: python -m unittest -v)"""
import csv
import json
import os
import tempfile
import unittest

import csv_export


class TestSaveCsv(unittest.TestCase):
    def test_save_csv_header_and_row(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = csv_export.save_csv({"ip": "8.8.8.8", "country": "United States"},
                                       os.path.join(tmp, "r.csv"))
            with open(path, newline="", encoding="utf-8") as f:
                rows = list(csv.reader(f))
        self.assertEqual(rows[0], ["ip", "country"])
        self.assertEqual(rows[1], ["8.8.8.8", "United States"])
        self.assertEqual(len(rows), 2)

    def test_save_csv_quotes_commas_and_nested_values(self):
        data = {"org": "Cloudflare, Inc.", "hosts": ["a", "b"]}
        with tempfile.TemporaryDirectory() as tmp:
            path = csv_export.save_csv(data, os.path.join(tmp, "r.csv"))
            with open(path, newline="", encoding="utf-8") as f:
                row = next(csv.DictReader(f))
        self.assertEqual(row["org"], "Cloudflare, Inc.")
        self.assertEqual(json.loads(row["hosts"]), ["a", "b"])

    def test_save_csv_default_filename(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = os.getcwd()
            os.chdir(tmp)
            try:
                name = csv_export.save_csv({"ip": "1.1.1.1"})
                self.assertTrue(name.startswith("ip_report_") and name.endswith(".csv"))
                self.assertTrue(os.path.exists(name))
            finally:
                os.chdir(old)


if __name__ == "__main__":
    unittest.main()
