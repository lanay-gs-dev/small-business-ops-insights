import unittest
from pathlib import Path
from insights import analyze
class InsightsTests(unittest.TestCase):
    def setUp(self): self.text=Path('data/sample/customer_activity_sample.csv').read_text()
    def test_sample(self):
        r=analyze(self.text,'2026-07-04')
        self.assertEqual(r['active_customers'],5)
        self.assertEqual(r['monthly_recurring_revenue_estimate'],'885')
        self.assertEqual(len(r['at_risk']),2)
        self.assertEqual(r['visits_current'],32)
    def test_duplicates(self):
        with self.assertRaises(ValueError): analyze(self.text.replace('CUST-002','CUST-001'),'2026-07-04')
    def test_future(self):
        with self.assertRaises(ValueError): analyze(self.text,'2026-01-01')
    def test_missing(self):
        with self.assertRaises(ValueError): analyze('id\n1','2026-07-04')
