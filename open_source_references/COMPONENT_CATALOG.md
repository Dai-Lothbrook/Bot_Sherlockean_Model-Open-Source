# Component Catalog

Seven groups of candidate components were evaluated. IDs follow the internal audit ledger (gaps in numbering are components that were evaluated and not carried forward).

Decision vocabulary: **ADOPT** (use as a pinned dependency or near-verbatim), **ADAPT** (reuse with changes), **TEST** (promising; must be benchmarked first), **REFERENCE ONLY** (ideas only; no code may be used).

| Group | ID | Component | Source (repo @ commit) | License | Functionality | Sherlock relevance | Proposed decision | Integration status |
|---|---|---|---|---|---|---|---|---|
| 1 | OS-001 | Metaculus API client | forecasting-tools @ `89e1d54` | MIT | Fetch/filter Metaculus questions; post binary probabilities, numeric CDFs, multiple-choice forecasts and comments | Would fill the `metaculus` platform adapter that the Runtime tool registry lists as *not implemented* | ADOPT (as a pinned dependency, behind a Sherlock interface) | **Not integrated · not tested** |
| 2 | OS-003 | Numeric CDF (`NumericDistribution`) | forecasting-tools @ `89e1d54` | MIT | Turns declared percentiles into a Metaculus-compatible 201-point CDF with boundary semantics and validation | Baseline numeric submission transform; reference for group 3 | TEST | **Not integrated · not tested** |
| 3 | OS-004 / OS-005 | PCHIP numeric pipeline + its test suite | NoStream @ `6489289` | MIT (lineage question open) | PCHIP CDF construction with repair tiers, clamping, tail widening, discrete snapping, date axis; executable tests | Candidate improvement over group 2 — only if it beats it in tests | ADAPT / TEST | **Not integrated · not tested** |
| 4 | OS-006 / OS-007 | LLM client + monetary cost manager | forecasting-tools @ `89e1d54` | MIT | LiteLLM-based wrapper with retry, cost tracking, rate limiting and hard budget caps | Candidate model-registry client and run-level cost accounting for the Runtime | TEST (adopt-vs-build spike first) | **Not integrated · not tested** |
| 5 | OS-009 | Scoring utilities | NoStream @ `6489289` | MIT (lineage question open) | Proper scoring rules: Brier, log, CRPS (numeric), PMF / multiple-choice log score | Foundations for the planned evaluation layer (Rooms 6–8, not yet specified in this repository) | ADAPT (extract math, retest) | **Not integrated · not tested** |
| 6 | OS-012 | Median aggregation baselines | forecasting-tools @ `89e1d54` | MIT | Median aggregation for binary and multiple-choice reports (numeric aggregation lives in OS-003) | Baseline arm for any aggregation comparison | TEST | **Not integrated · not tested** |
| 6 | OS-013 | Trimmed log-odds aggregation + horizon-dependent extremization | Cassandra @ `030c354` | **No verified license** | Drops min/max when ≥5 forecasts, averages in log-odds space, applies an extremization factor scaled by horizon | Design idea for an aggregation experiment | REFERENCE ONLY — **reimplement independently from the mathematics** if experiments justify it | **Not integrated · no code copied** |
| 7 | OS-016 | API identity preflight | NoStream @ `6489289` | MIT (lineage question open) | Verifies that an API host answers like the real platform before any authenticated request | Security check for platform adapters | ADAPT | **Not integrated · not tested** |

## Notes

- Several tested-in-upstream behaviours (for example the upstream unit tests accompanying OS-003, OS-005, OS-006/007, OS-012 and OS-016) are described here only as *specifications that exist upstream*. They have not been run against Sherlock.
- The upstream `ForecastBot` orchestration class in forecasting-tools was **rejected** as an orchestrator in the internal audit because its orchestration conflicts with Sherlock's Runtime lifecycle (see `docs/runtime/`).
- Third-party package licenses (for example litellm, scipy, numpy) were **not** verified.
