# Small Business Operations Insights

A working local analytics and intelligent automation MVP for a synthetic service business. Turn attendance records into transparent outreach decisions, with a persistent review queue and audit trail.

## Run

Python 3.10+, no packages or cloud resources:

```bash
python3 server.py
# Open http://127.0.0.1:8766
python3 insights.py --as-of 2026-07-04
python3 -m automation.outreach --as-of 2026-07-04
python3 -m unittest discover -s tests -v
```

The dashboard uses synthetic sample data. Choose July 4, 2026, generate a report, create review tasks, approve one and mark it complete. Repeating queue creation for the same date/customer does not duplicate tasks. `outreach.sqlite` persists local state; deleting it resets the demo. An optional Streamlit view is available with `streamlit run app.py` if installed.

## Implemented and tested

- CSV field, identifier, status, numeric range and date validation.
- Attendance totals and change, active-customer share, estimated recurring fees and location breakdown.
- Explainable outreach rules: 14+ days without a visit or at least a 50% attendance decline among active customers.
- Deterministic weekly owner summary tied directly to measured values.
- SQLite automation queue, duplicate suppression, review transitions and timestamped actor audit records.
- Browser dashboard and JSON report/queue endpoints.

Sample result: **5 active customers, $885 estimated monthly recurring fees, 32 visits, 2 outreach flags**. These are synthetic demo results. Active share is not cohort retention; monthly fees are not collected revenue; flags are not calibrated churn probabilities. The summary is template-generated, not an LLM claim.

```mermaid
flowchart TD
    A[Synthetic CSV] --> B[Validation]
    B --> C[Metrics and outreach rules]
    C --> D[Dashboard and owner summary]
    C --> E[Idempotent SQLite queue]
    E --> F[Human review]
    F --> G[Approved or dismissed]
    G --> H[Completion and audit receipt]
```

## Intelligent automation demonstration

`automation/outreach.py` implements a useful business process: convert explainable signals into an accountable work queue. Allowed transitions are `pending_review → approved → completed` and `pending_review → dismissed`. Approval records a reviewer. It does not send messages, contact customers or modify billing systems. The dashboard's reviewer field is an audit label, not authenticated identity.

## Interview walkthrough

1. Explain disconnected spreadsheets and missed follow-up as the business problem.
2. Show the sample metrics and how `analyze` computes each field.
3. Explain why inactivity and attendance decline are transparent starting rules.
4. Run queue creation twice and show duplicate suppression.
5. Discuss separating recommendations, approval and external actions.

## Validation and limitations

Seven tests pass locally, including numeric outputs, duplicate rejection, future-date rejection, idempotency, transition control audit counts and in-memory HTTP request/response workflows. Live HTTP/browser execution is blocked by the current execution environment; the server has not been visually verified here. No live LLM summary, CRM connector, email delivery, production authentication, multi-user authorization or cloud deployment is implemented. Streamlit is optional and unverified locally. Future work: labeled retention evaluation, cohort metrics, retry-safe CRM adapters and authenticated approvals. AWS Lambda, S3 and managed database services are deployment options only; no infrastructure is provisioned.
