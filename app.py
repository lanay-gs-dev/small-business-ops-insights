from pathlib import Path
import streamlit as st
from insights import analyze
st.set_page_config(page_title='Operations Insights',layout='wide')
st.title('Small Business Operations Insights')
st.caption('Synthetic business data · Explainable outreach flags')
day=st.date_input('Report date',value=__import__('datetime').date(2026,7,4))
upload=st.file_uploader('Synthetic customer activity CSV',type=['csv'])
try:
    text=upload.getvalue().decode('utf-8-sig') if upload else (Path(__file__).parent/'data/sample/customer_activity_sample.csv').read_text()
    report=analyze(text,day.isoformat())
    a,b,c=st.columns(3)
    a.metric('Active customers',report['active_customers']);b.metric('Estimated monthly fees','$'+report['monthly_recurring_revenue_estimate']);c.metric('Outreach flags',len(report['at_risk']))
    st.info(report['summary']);st.dataframe(report['at_risk']);st.bar_chart(report['location_revenue'])
    import json
    st.download_button('Export report',json.dumps(report,indent=2),'operations-report.json')
except (ValueError,UnicodeError) as exc: st.error(str(exc))
