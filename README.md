# Small Business Operations Insights

A lightweight analytics and AI reporting project for a small service-based business. The MVP turns spreadsheet-style business data into retention insights, activity trends, and a plain-English weekly owner summary.

**Status:** Planning / MVP build.

## Problem

Small businesses often track customers, attendance, payments, and marketing activity across disconnected spreadsheets. That makes it hard for an owner to see what is working, who may be at risk of leaving, and what needs attention each week.

This project focuses on a practical question:

> What would a small business owner need to know every week to improve retention, sales visibility, and operational follow-up?

## MVP Goal

Build a simple workflow that turns sample business data into:

- retention insights
- basic activity trends
- simple revenue summaries
- at-risk customer flags
- a weekly AI-generated owner summary

## Current Scope

The first version is intentionally small:

- representative sample CSV data
- Python data processing
- retention and activity metrics
- simple reporting output
- AI-generated weekly summary draft

## Out Of Scope For MVP

- payment processing
- payroll
- real customer data
- full CRM replacement
- production authentication
- multi-location enterprise deployment

## Planned Workflow

```mermaid
flowchart LR
    A[Sample Business Data] --> B[Clean and Validate]
    B --> C[Metrics Engine]
    C --> D[Retention Risk Flags]
    C --> E[Revenue and Activity Summary]
    D --> F[Weekly Owner Summary]
    E --> F
```

## Tech Stack

### Planned / Target

- Python
- pandas
- CSV sample data
- Pydantic for validation
- LLM summary generation
- Streamlit or lightweight dashboard
- AWS deployment option later

## Roadmap

- [x] Define MVP scope
- [x] Create public project framing
- [x] Add representative sample data structure
- [ ] Build data loading and validation
- [ ] Add retention and activity metrics
- [ ] Add at-risk customer flagging
- [ ] Generate weekly owner summary
- [ ] Add simple dashboard or report view
- [ ] Document lessons learned and tradeoffs

## Design Principles

- Start with a useful weekly report before building a full dashboard.
- Use representative sample data only.
- Keep money movement outside the system; this project reports on data, not payments.
- Prefer simple metrics the owner can act on.
- Use AI to explain trends, not to hide unclear data.

## Repository Notes

This repository uses fictional sample data. No private business, customer, payment, or employer data is included.

