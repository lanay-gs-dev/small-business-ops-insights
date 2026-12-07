import unittest,tempfile
from pathlib import Path
from automation.outreach import enqueue,tasks,transition,connect
class AutomationTests(unittest.TestCase):
    def test_idempotency_and_review(self):
        with tempfile.TemporaryDirectory() as d:
            db=str(Path(d)/'queue.db');report={'as_of':'2026-07-04','at_risk':[{'customer_id':'SYN-1','reasons':['attendance decline']}]}
            self.assertEqual(enqueue(db,report),1);self.assertEqual(enqueue(db,report),0)
            task=tasks(db)[0]['id']
            with self.assertRaises(ValueError): transition(db,task,'completed','steward')
            transition(db,task,'approved','steward');transition(db,task,'completed','steward')
            self.assertEqual(tasks(db)[0]['status'],'completed')
            with connect(db) as conn: self.assertEqual(conn.execute('SELECT count(*) FROM audit').fetchone()[0],3)
    def test_missing_reviewer(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError): transition(str(Path(d)/'db'),'unknown','approved','')
