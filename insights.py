"""Deterministic, auditable operations analytics over synthetic CSV records."""
import csv
import io
from datetime import date
from decimal import Decimal, InvalidOperation

def analyze(text, as_of):
    today=date.fromisoformat(as_of)
    reader=csv.DictReader(io.StringIO(text))
    required={'customer_id','location','program','last_visit_date','visits_last_30_days','visits_previous_30_days','status','monthly_fee','lead_source'}
    if not required.issubset(reader.fieldnames or []): raise ValueError('Missing required columns')
    records=list(reader)
    if not records: raise ValueError('No records')
    seen=set(); risks=[]; current=previous=active=0; revenue=Decimal('0'); locations={}
    for row in records:
        cid=row['customer_id']
        if not cid or cid in seen: raise ValueError('Customer IDs must be unique and nonempty')
        seen.add(cid)
        try:
            visits=int(row['visits_last_30_days']); prior=int(row['visits_previous_30_days'])
            fee=Decimal(row['monthly_fee']); last=date.fromisoformat(row['last_visit_date'])
        except (ValueError,TypeError,InvalidOperation) as exc: raise ValueError('Invalid numeric or date value') from exc
        if visits<0 or prior<0 or not fee.is_finite() or fee<0 or last>today: raise ValueError('Invalid range or future visit')
        if row['status'] not in ('active','inactive'): raise ValueError('Unknown status')
        current+=visits; previous+=prior
        if row['status']=='active':
            active+=1; revenue+=fee
            locations[row['location']]=locations.get(row['location'],Decimal('0'))+fee
            reasons=[]
            if (today-last).days>=14: reasons.append('no visit in 14+ days')
            if prior>0 and visits/prior<=0.5: reasons.append('attendance declined 50% or more')
            if reasons: risks.append({'customer_id':cid,'reasons':reasons})
    result={'as_of':as_of,'customers':len(records),'active_customers':active,'active_share':active/len(records),'monthly_recurring_revenue_estimate':str(revenue),'visits_current':current,'visits_previous':previous,'visit_change_pct':round((current-previous)/previous*100,2) if previous else None,'at_risk':risks,'location_revenue':{k:str(v) for k,v in locations.items()}}
    result['summary']=f"As of {as_of}, {active} active customers represent ${revenue} in estimated monthly recurring fees. Attendance totals {current} visits versus {previous} previously. Review {len(risks)} active customers flagged for outreach. Fees are not cash collections; these flags are rules, not churn predictions."
    return result

if __name__=='__main__':
    import argparse,json
    from pathlib import Path
    parser=argparse.ArgumentParser();parser.add_argument('--input',default='data/sample/customer_activity_sample.csv');parser.add_argument('--as-of',required=True)
    args=parser.parse_args();print(json.dumps(analyze(Path(args.input).read_text(),args.as_of),indent=2))
