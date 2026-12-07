"""Dependency-free analytics dashboard. Synthetic sample only; loopback binding."""
from http.server import BaseHTTPRequestHandler,HTTPServer
from pathlib import Path
import json
from insights import analyze
from automation.outreach import enqueue,tasks,transition
ROOT=Path(__file__).parent
HTML='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Operations Insights</title><style>body{font:16px system-ui;background:#eef3f8;color:#15304b;max-width:1000px;margin:40px auto;padding:20px}section{background:white;padding:24px;border-radius:12px;margin:20px 0}button,input{font:inherit;padding:10px}button{background:#147d78;color:white;border:0}pre{white-space:pre-wrap}#error{color:#a00}</style><h1>Operations Insights & Outreach</h1><p>Synthetic service business · Analytics to accountable action</p><section><label>Report date <input id="date" type="date" value="2026-07-04"></label> <button id="run">Generate report</button><p id="error" role="alert"></p><h2 id="metrics"></h2><p id="summary"></p><pre id="risks"></pre><button id="queue" disabled>Create review tasks</button></section><section><h2>Human review queue</h2><label>Reviewer <input id="reviewer" value="Demo steward"></label><div id="tasks"></div></section><script>
const el=id=>document.getElementById(id);async function api(path,body){let r=await fetch(path,body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{});let d=await r.json();if(!r.ok)throw Error(d.error);return d}async function queue(){let d=await api('/api/tasks');el('tasks').replaceChildren();for(let t of d){let p=document.createElement('p');p.textContent=t.customer+' · '+t.report_date+' · '+t.status+' ';for(let s of (t.status==='pending_review'?['approved','dismissed']:t.status==='approved'?['completed']:[])){let b=document.createElement('button');b.textContent=s;b.onclick=async()=>{try{await api('/api/review',{id:t.id,status:s,actor:el('reviewer').value});queue()}catch(e){el('error').textContent=e.message}};p.appendChild(b)}el('tasks').appendChild(p)}}el('run').onclick=async()=>{try{let r=await api('/api/report',{date:el('date').value});el('metrics').textContent=r.active_customers+' active customers · $'+r.monthly_recurring_revenue_estimate+' estimated monthly fees';el('summary').textContent=r.summary;el('risks').textContent=JSON.stringify(r.at_risk,null,2);el('queue').disabled=false}catch(e){el('error').textContent=e.message}};el('queue').onclick=async()=>{try{await api('/api/enqueue',{date:el('date').value});queue()}catch(e){el('error').textContent=e.message}};queue();</script></html>'''
def report(day):return analyze((ROOT/'data/sample/customer_activity_sample.csv').read_text(),day)
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def send(self,data,code=200,html=False):
        body=data.encode() if html else json.dumps(data).encode();self.send_response(code);self.send_header('Content-Type','text/html; charset=utf-8' if html else 'application/json');self.send_header('X-Content-Type-Options','nosniff');self.end_headers();self.wfile.write(body)
    def do_GET(self):
        if self.path=='/':self.send(HTML,html=True)
        elif self.path=='/api/tasks':self.send(tasks(ROOT/'outreach.sqlite'))
        else:self.send({'error':'Not found'},404)
    def do_POST(self):
        try:
            if self.headers.get('Origin') not in (None,'http://127.0.0.1:8766','http://localhost:8766'): raise ValueError('Origin not allowed')
            if self.headers.get('Content-Type')!='application/json':raise ValueError('JSON required')
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<10000:raise ValueError('Request size invalid')
            d=json.loads(self.rfile.read(n))
            if self.path=='/api/report':self.send(report(d['date']))
            elif self.path=='/api/enqueue':self.send({'created':enqueue(ROOT/'outreach.sqlite',report(d['date']))})
            elif self.path=='/api/review':transition(ROOT/'outreach.sqlite',d['id'],d['status'],d['actor']);self.send({'updated':True})
            else:self.send({'error':'Not found'},404)
        except (ValueError,KeyError,TypeError) as exc:self.send({'error':str(exc)},400)
if __name__=='__main__':
    print('Operations dashboard: http://127.0.0.1:8766');HTTPServer(('127.0.0.1',8766),Handler).serve_forever()
