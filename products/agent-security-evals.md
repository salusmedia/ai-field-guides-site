# Production AI Agent Security & Evals: Field Guide

- **Book:** 2 of 6 (Engineering Trilogy · 2 of 3)
- **Price:** $29 USD (one-time payment, no subscription)
- **Format:** Offline ZIP (`AI_Agent_Security_Evals_Field_Guide_Complete_Bilingual.zip`, ~105 KB) — self-contained HTML5 with EN / 中文 toggle + Print-to-PDF (`@media print`)
- **HTML Page:** https://ai-field-guides-site-production.up.railway.app/products/agent-security-evals.html
- **Buy on Whop:** https://whop.com/medai-deepdive/production-ai-agent-security-evals-field-guide-5-ch-bilingual

## Overview
A strictly defensive, 100% offline bilingual field guide focused on what actually breaks in production agents: indirect prompt injection, privilege escalation, eval drift, runaway loop bills, and missing audit trails. Includes 5 Python 3 stdlib modules and 20 graded review checks.

## Key Highlights
- Strictly defensive scope: securing, sandboxing, evaluating, and auditing your own agents
- 10+ offline labs: indirect injection defense, approval gates, allowlist tester, judge-bias calibrator, breaker state machine
- 5 copy-ready Python 3 stdlib modules (prompt_boundary.py, safe_tool_dispatcher.py, eval_harness.py, budget_circuit_breaker.py, audit_logger.py)
- Persistent 8-gate pre-launch security scorecard (localStorage) + 5 architecture review Q&As

## Chapters
- **Ch 1: Threat Modeling & Prompt Injection Defense** — Indirect injection attack/defense simulator, trust-boundary matrix, Python 3 prompt_boundary.py nonce wrapper, and 4 review checks.
- **Ch 2: Least-Privilege Tool Execution & Sandboxing** — Permission-scope and approval-gate simulator, allowlist policy tester (path traversal, SQL, HTTP host), Python 3 safe_tool_dispatcher.py, and 4 review checks.
- **Ch 3: Deterministic & LLM-as-a-Judge Eval Harnesses** — Golden dataset and rubric scorer lab, judge-bias and calibration simulator, Python 3 eval_harness.py CI runner, and 4 review checks.
- **Ch 4: Agent Loops, Runaway Cost & Circuit Breakers** — 30-day step-budget and token-storm simulator, live loop detector and circuit-breaker state machine, Python 3 budget_circuit_breaker.py, and 4 review checks.
- **Ch 5: CI/CD Red-Teaming, Audit Logs & Launch Readiness** — Persistent 8-gate pre-launch security scorecard, redacted JSONL audit-log builder lab, 5 tough architecture review Q&As, Python 3 audit_logger.py, and 4 review checks.

## Who This Is For
- Working software engineers, AI app developers, and tech leads deploying or reviewing tool-calling agents
- Teams establishing defensive guardrails, CI evaluation harnesses, and audit trails before launch

## Who This Is NOT For
- Readers looking for offensive pentesting or exploitation techniques
- Model pre-training or RLHF math researchers
- Complete beginners who have not yet learned basic programming syntax

## Disclaimer
All interactive labs run 100% locally in the browser with no API keys required. Cost and pricing figures inside calculators reflect illustrative late-2026 reference values for order-of-magnitude modeling only.
