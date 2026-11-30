# GOOGLE HARNESS LESSONS — Sherlock Forecasting System

**Status:** Research-to-implementation backlog; proposals to test, **not** activated production policy.
**Date:** 2026-11-30
**Scope:** Harness engineering; proposal–probe–composition experimental loop; memory, observability, versioning and red teaming across Rooms 1–8.
**Basis:** Sherlock project discussion, current Sherlock GitHub architecture and the earlier Harness² discussion. Revalidate Google primary paper/repository, benchmark numbers and implementation details before attributing precise experimental findings to Google.

## 1. Why the harness matters

The model supplies judgments and action proposals. The **harness** is the surrounding execution system: rules, context construction, available tools, state/memory, workflow controller, permissions, budgets, retries, validators and logs.

**Same model, different results** is a plausible architectural proposition: changes in retrieval, tool use, context, control flow and validation can change observed performance without changing model weights. **For forecasting, the magnitude and direction must be tested**, not presumed. Harness engineering is a *system-operation method*, separate from Sherlock's eight-stage epistemic forecasting method.

A rule merely stated inside a prompt is advice; whenever practical, make a critical condition executable and testable in the controller. Examples: stop at information cutoff; enforce schema; check eligible population; bound tool spending; compare serialized forecast with accepted payload. Rules still need prompts/Skills when their meaning depends on interpretation.

## 2. Propose → Probe → Compose

### PROPOSE — generate a narrow candidate improvement
Read a concrete failure trace and propose a single actionable patch, with:
- affected room, file path and component;
- failure mode and hypothesis about its cause;
- minimal edit/diff;
- expected measurable behavior improvement;
- risks, dependencies, rollback path and tests.

Example: Room 4B fails to paginate a registry query. Propose an adapter loop with page tokens, dedupe keys and a completion check. **Do not merely add a long instruction to "search better".**

### PROBE — test the candidate, with controls
Run the same task/cases in baseline and patched versions while holding constant the question, resolution rules, information cutoff, allowed tools, budgets, model version and (where feasible) seed. Collect:
- correctness of retrieval / coverage;
- provenance and temporal validity;
- output schema validity;
- failures, recoveries and latency;
- input/output tokens, research cost, reasoning cost, overhead;
- probability change when forecasting is involved;
- resolved-question score only if outcome is available and uncontaminated.

For stochastic tasks, use more than one repeat or matched case when feasible. Keep holdouts. A patch can fix one failure and cause regressions elsewhere.

### COMPOSE — promote only tested compatible improvements
Review patch evidence, check interactions with existing guardrails, choose keep / revise / reject / retest, run regression suite, version the decision and provide rollback. A patch belongs in production only after passing the relevant gates and receiving approval. **No autonomous self-modification of live tournament code by default.**

## 3. What to reuse or adapt for Sherlock

| Component | Sherlock application | Primary owner | Test |
|---|---|---|---|
| Propose engine | Turn a FailureRecord/trace into minimal change request | Room 7 / Evaluation Lab | Candidate links to observed failure and exact files |
| Probe harness | Paired baseline-vs-patch replay | Room 7 | Same as-of cutoff and deterministic fixtures |
| Compose policy | Patch promotion, compatibility and rollback | Room 7 + governance | Regression suite before adoption |
| Traces | Request, source, model, tool call, token, cost, error, version, output | Room 6A | One run reconstructable end-to-end |
| Improvement memory | Decisions, gotchas, patch evidence, regression links | Versioned repo + optional Room 8 memory service | Can reproduce why a change was accepted |
| Executable controls | Hard cutoff, tool budgets, retry limits, payload integrity | Rooms 4B, 5B, 5C, platform adapter | Inject failure / exceed cap / round-trip |
| Skills/context | Concise context with critical constraints, source provenance, uncertainties | Room 3 + Room 4D | Compare focused vs bloated context |
| Independent research modes | Shared vs isolated evidence for scientific JSD tests | Room 4 + Runtime + Lab | No cross-run information contamination |

**Operational boundaries:** Room 4 returns evidence, not probability deltas; Skill 6/Runtime own probability synthesis; Room 6A stores traces, Room 7 judges experiments. Tournament adapters own submission checks, whatever their finalized room numbering.

## 4. Candidate experiments — targeted at forecasting

**H2-T1 — Target integrity.** Prompt-only instruction versus validator gate for resolver field, unit, eligible universe and cutoff. Measure invalid-target rate and time to detection.

**H2-T2 — Search pagination.** Baseline registry retrieval vs paginated/filtered retrieval; compare counts, eligible IDs, deduplication, missingness and cost.

**H2-T3 — Temporal leakage.** Inject post-cutoff publications and missing publication dates; verify quarantine in 4B and 4C.

**H2-T4 — Evidence independence.** Duplicate a syndicated report across many URLs; compare source-origin detection and the resulting forecast changes.

**H2-T5 — Context construction.** Compare raw long research dump versus compact EvidenceCards with uncertainty and unresolved conflicts; measure factual recall, forecast quality and token cost.

**H2-T6 — Budget/retries.** Inject 429, timeout, broken JSON, exhausted credit and interrupted execution; verify safe recovery, checkpointing and bounded costs.

**H2-T7 — Output identity.** Compare raw forecast, transformed forecast, serialized payload and platform read-back; test quantile and PMF integrity.

**H2-T8 — Forecaster configuration.** One vs two forecasters, and shared vs independent research for JSD simulations; evaluate added diversity, informativeness, cost and resolved-question scores. Do not assume more agents help.

**H2-T9 — Patch-composition interference.** Combine two individually useful fixes and test whether their interaction causes a regression (for example clipping plus calibration).

## 5. Minimal files to add when Room 7 is implemented

Suggested future artifacts (not created by this document):
- `evaluation_lab/harness_improvements/proposals/`: one versioned patch proposal per failure;
- `evaluation_lab/harness_improvements/probes/`: paired configs, run IDs, metrics, traces and tests;
- `evaluation_lab/harness_improvements/decisions/`: keep/reject and justification;
- `evaluation_lab/harness_improvements/regressions/`: reusable bug fixtures and regression tests;
- a small manifest mapping patch → room → files → baseline run → probe run → decision → deployed version → rollback.

Do not create a second ontology for those records when `FailureRecord`, `ForecastRun`, `Postmortem` and current traces already carry the required identity. Add lightweight links/metadata first.

## 6. Integration plan and priority

**V0.1 now:** keep stable execution IDs and provenance, inspectable failure records, deterministic validations, test fixtures, and versioned decisions. No complex automated patch optimiser is required to launch.

**After baseline runs:** begin manually with Propose–Probe–Compose on reproducible failures. Use 4–8 well-chosen adversarial cases before expanding to large backtests.

**Evaluation Lab later:** add a proposal generator and semantically scored probes calibrated against human review; still require promotion gates.

**Readiness criteria:** a change is not called an improvement merely because it produces a longer rationale, more tools, more forecasts or a larger JSD. It must fix the targeted failure or improve a pre-registered metric without unacceptable regression.

## 7. Working source and verification notes

- Sherlock canonical material: `docs/architecture/FORECASTING_METHOD.md`, `docs/architecture/CONSTITUTION.md`, `docs/information_engine/`, `docs/runtime/`, `schemas/`, `skills/`.
- Project consolidation: `SHERLOCK_CONSOLIDADO_LICOES_DECISOES_IMPLEMENTACAO_2026-11-29.md`.
- Google Harness² research / source-code claims, including claimed gains of +11.5 points and other numbers seen in an infographic, **are not independently validated in this file**. Before code adoption, verify the exact official repository, license, algorithm, workload and benchmark definitions. We are extracting a testable architectural pattern, **not importing claimed scores into Sherlock**.

## 8. Decision requested when Room 7 begins

Adopt **Propose → Probe → Compose** as an experiment-control workflow and versioned improvement registry; implement minimal run tracing and regression checks first. Test separately whether this workflow improves forecasting accuracy, scientific reproducibility or operational reliability at acceptable cost.
