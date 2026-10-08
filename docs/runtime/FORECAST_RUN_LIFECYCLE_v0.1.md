# SHERLOCK FORECASTING SYSTEM
## ROOM 5B.4 — Forecast Run Lifecycle v0.1

**Status:** `ROOM 5B.4 = IMPLEMENTED DRAFT`

Lifecycle answers: **What state is this ForecastRun in, and when does it complete, retry, block, fail, or create a reforecast?** It does not choose which epistemic Skill runs next.

```mermaid
stateDiagram-v2
 [*] --> CREATED
 CREATED --> RESOLUTION_CHECKED
 RESOLUTION_CHECKED --> ROUTED
 ROUTED --> PRIOR_ESTABLISHED
 PRIOR_ESTABLISHED --> RESEARCHING
 PRIOR_ESTABLISHED --> FORECASTING
 RESEARCHING --> EVIDENCE_READY
 EVIDENCE_READY --> FORECASTING
 FORECASTING --> SYNTHESIZING
 SYNTHESIZING --> QA
 QA --> COMPLETED
 RESEARCHING --> RETRYABLE_FAILURE
 FORECASTING --> RETRYABLE_FAILURE
 SYNTHESIZING --> RETRYABLE_FAILURE
 QA --> RETRYABLE_FAILURE
 RETRYABLE_FAILURE --> RESEARCHING
 RETRYABLE_FAILURE --> FORECASTING
 RETRYABLE_FAILURE --> SYNTHESIZING
 RETRYABLE_FAILURE --> QA
 RETRYABLE_FAILURE --> BLOCKED
 RETRYABLE_FAILURE --> FAILED
```

Every run preserves run/question/parent IDs, timestamps, status, system/runtime version, experiment/treatment, human mode, active output, output history, retry count, and transition history.

Retries require an explicit `RETRYABLE_FAILURE` trigger and are bounded by `retry_ceiling`. After the ceiling the run must fallback, block, or fail explicitly; infinite loops are prohibited.

Reforecast always creates a **new ForecastRun** linked by `parent_run_id`. Supported outcomes are `NO_MATERIAL_UPDATE`, `LIGHT_REFORECAST`, and `DEEP_REFORECAST`. A no-material-update child may preserve the current active output while still recording the review.

Only one active output ID is designated at a time; replaced outputs move to history rather than being overwritten.

Every transition records prior/next state, reason, trigger, retry count, parent relation, timestamp, and optional metadata for Rooms 6–7.
