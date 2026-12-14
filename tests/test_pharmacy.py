import csv
import tempfile
import unittest
from datetime import date
from pathlib import Path

from src.pharmacy import PharmacyStockManager


class PharmacyStockManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.csv_path = Path(self.temp_dir.name) / "medicines.csv"
        self.manager = PharmacyStockManager(self.csv_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_persist_medicine(self):
        item = self.manager.add_medicine("Test Drug", "Example", 12, "2027-01-01", "Test")
        reloaded = PharmacyStockManager(self.csv_path)
        self.assertEqual(item["id"], "1")
        self.assertEqual(reloaded.list_medicines()[0]["name"], "Test Drug")

    def test_reject_invalid_expiry_date(self):
        with self.assertRaises(ValueError):
            self.manager.add_medicine("Drug", "Ingredient", 1, "01/01/2027", "Test")

    def test_reject_negative_quantity(self):
        with self.assertRaises(ValueError):
            self.manager.add_medicine("Drug", "Ingredient", -1, "2027-01-01", "Test")

    def test_stock_cannot_become_negative(self):
        item = self.manager.add_medicine("Drug", "Ingredient", 2, "2027-01-01", "Test")
        with self.assertRaises(ValueError):
            self.manager.update_stock(item["id"], -3)

    def test_update_stock(self):
        item = self.manager.add_medicine("Drug", "Ingredient", 2, "2027-01-01", "Test")
        updated = self.manager.update_stock(item["id"], 5)
        self.assertEqual(updated["quantity"], 7)

    def test_delete_medicine(self):
        item = self.manager.add_medicine("Drug", "Ingredient", 2, "2027-01-01", "Test")
        self.manager.delete_medicine(item["id"])
        self.assertEqual(self.manager.list_medicines(), [])

    def test_low_stock_report(self):
        self.manager.add_medicine("Few", "Ingredient", 4, "2027-01-01", "Test")
        self.manager.add_medicine("Many", "Ingredient", 20, "2027-01-01", "Test")
        self.assertEqual([x["name"] for x in self.manager.low_stock_report()], ["Few"])

    def test_expiry_report_statuses(self):
        self.manager.add_medicine("Expired", "A", 2, "2026-01-01", "Test")
        self.manager.add_medicine("Soon", "B", 2, "2026-12-20", "Test")
        self.manager.add_medicine("Valid", "C", 2, "2027-12-20", "Test")
        results = self.manager.expiry_report(today=date(2026, 12, 14))
        statuses = {row[0]["name"]: row[1] for row in results}
        self.assertEqual(statuses["Expired"], "EXPIRED")
        self.assertEqual(statuses["Soon"], "EXPIRING SOON")
        self.assertEqual(statuses["Valid"], "OK")

    def test_search_by_active_ingredient(self):
        self.manager.add_medicine("Pain Tablet", "Paracetamol", 5, "2027-01-01", "Test")
        self.assertEqual(len(self.manager.search_medicines("para")), 1)


if __name__ == "__main__":
    unittest.main()
