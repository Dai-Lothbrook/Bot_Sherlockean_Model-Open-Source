# Adoption Status

**Summary: nothing from the external repositories is integrated into Sherlock, and nothing has been tested by this project.**

Status vocabulary

- `NOT INTEGRATED` — no Sherlock code calls the component.
- `NOT TESTED` — the component has not been executed in a Sherlock test run.
- `PROPOSAL` — the decision column is a recommendation, not an approved change.

| ID | Component | Proposed decision | Code in this repo? | Tested by Sherlock? | Integrated? | Blocking items before any integration |
|---|---|---|---|---|---|---|
| OS-001 | Metaculus API client | ADOPT | No | No | No | Pin version; dependency-license check; wrap behind a Sherlock adapter interface; API-identity preflight (OS-016) first |
| OS-003 | Numeric CDF | TEST | No | No | No | Benchmark against Sherlock numeric requirements; confirm boundary semantics |
| OS-004 / OS-005 | PCHIP pipeline + tests | ADAPT / TEST | No | No | No | Resolve NoStream lineage question; needs Python ≥ 3.12 for some upstream test helpers; must beat OS-003 to be promoted |
| OS-006 / OS-007 | LLM client + cost manager | TEST | No | No | No | Adopt-vs-build spike; dependency-license check (litellm and others) |
| OS-009 | Scoring utilities | ADAPT | No | No | No | Extract math, retest independently; evaluation layer not yet specified here |
| OS-012 | Median baselines | TEST | No | No | No | Used only as baseline arm of an aggregation comparison |
| OS-013 | Trimmed log-odds + extremization | REFERENCE ONLY | **No (none may be copied)** | No | No | License unverified; independent reimplementation + validated calibration evidence required (see Constitution, Deferred Experimental Principles) |
| OS-016 | API identity preflight | ADAPT | No | No | No | Resolve NoStream lineage question; reimplement/adapt behind platform adapter |

## What *is* in this repository

Sherlock's own Information Engine (`information_engine/`) and Runtime (`runtime/`) are original drafts. They were **not** derived from the components above; they interoperate with the external ecosystem only in concept (for example, the Runtime tool registry names `metaculus` as a future platform adapter and marks it `enabled: false`).

## Update policy

This file changes only when a component is actually tested or integrated, with a link to the test evidence. Until then the answer for every row is "No".
