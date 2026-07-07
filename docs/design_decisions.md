# Design Decisions

## Keep The MVP Small

The original concept could grow into a full CRM, analytics platform, and dashboard. The MVP focuses only on the smallest useful workflow: sample data in, weekly owner insight out.

## Use Sample Data First

The public version uses fictional data so the project can show the workflow without exposing private business information.

## Separate Reporting From Payments

This project does not process payments or replace accounting tools. It may analyze exported payment or sales data later, but money movement stays with proven providers.

## Use AI For Summaries, Not Core Math

Metrics such as activity change, retention risk, and revenue movement should be calculated deterministically. The LLM layer should explain the results in plain English.

## Build For Explainability

The owner summary should be traceable back to the underlying data so the system remains useful and trustworthy.

