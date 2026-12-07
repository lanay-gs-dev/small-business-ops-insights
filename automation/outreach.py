"""Idempotent outreach queue, human approval, and auditable state changes."""
import sqlite3
import json
from datetime import datetime,timezone

def connect(path):
    conn=sqlite3.connect(path)
    conn.execute('CREATE TABLE IF NOT EXISTS tasks (id TEXT PRIMARY KEY, customer TEXT, report_date TEXT, reasons TEXT, status TEXT)')
    conn.execute('CREATE TABLE IF NOT EXISTS audit (task_id TEXT, event TEXT, actor TEXT, created TEXT)')
    return conn

def enqueue(path,report):
    created=0
    with connect(path) as conn:
        for risk in report['at_risk']:
            task_id=report['as_of']+':'+risk['customer_id']
            cursor=conn.execute('INSERT OR IGNORE INTO tasks VALUES (?,?,?,?,?)',(task_id,risk['customer_id'],report['as_of'],json.dumps(risk['reasons']),'pending_review'))
            if cursor.rowcount:
                created+=1
                conn.execute('INSERT INTO audit VALUES (?,?,?,?)',(task_id,'created','automation',datetime.now(timezone.utc).isoformat()))
    return created

def transition(path,task_id,target,actor):
    if not actor.strip(): raise ValueError('Reviewer required')
    allowed={'pending_review':{'approved','dismissed'},'approved':{'completed'}}
    with connect(path) as conn:
        row=conn.execute('SELECT status FROM tasks WHERE id=?',(task_id,)).fetchone()
        if row is None or target not in allowed.get(row[0],set()): raise ValueError('Invalid transition')
        cursor=conn.execute('UPDATE tasks SET status=? WHERE id=? AND status=?',(target,task_id,row[0]))
        if cursor.rowcount!=1: raise ValueError('Concurrent update; refresh and retry')
        conn.execute('INSERT INTO audit VALUES (?,?,?,?)',(task_id,target,actor,datetime.now(timezone.utc).isoformat()))

def tasks(path):
    with connect(path) as conn:
        conn.row_factory=sqlite3.Row
        return [dict(r) for r in conn.execute('SELECT * FROM tasks ORDER BY id')]

if __name__=='__main__':
    import argparse
    from pathlib import Path
    from insights import analyze
    p=argparse.ArgumentParser();p.add_argument('--as-of',required=True);p.add_argument('--db',default='outreach.sqlite');args=p.parse_args()
    report=analyze(Path('data/sample/customer_activity_sample.csv').read_text(),args.as_of)
    print(json.dumps({'created':enqueue(args.db,report),'tasks':tasks(args.db)},indent=2))
