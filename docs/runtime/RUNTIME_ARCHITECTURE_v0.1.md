# SHERLOCK FORECASTING SYSTEM
## ROOM 5B.1 — Runtime Architecture v0.1

**Status:** `ROOM 5B.1 = IMPLEMENTED DRAFT`

Room 5B.1 defines the operational spine from Question intake to ForecastOutput without rewriting Rooms 2–4.

## Hard epistemic invariant

**PRIOR BEFORE CURRENT EVIDENCE.**

Whenever epistemically feasible, Sherlock records an ex-ante `p0` and plausible range before current-case evidence enters the run. If a defensible ReferenceClass/BaseRate does not exist, Sherlock records `NO_DEFENSIBLE_REFERENCE_CLASS` and constructs a structural/outside-view prior rather than fabricating a base rate.

Every posterior must remain attributable to `p0`, including `delta_from_prior = posterior - p0`.

## Runtime flow

```mermaid
flowchart TD
    Q[Question] --> R[Resolution Audit]
    R --> T[Typing / Domain Profile / Depth]
    T --> F[Open ForecastRun]
    F --> O[Outside View / Reference Class / Base Rate]
    O --> P[p0 + plausible range]
    P --> C[Causal / Statistical Model + Rivals]
    C --> I{Need current information?}
    I -- yes --> RR[ResearchRequest]
    RR --> IE[Room 4 Information Engine]
    IE --> EC[EvidenceCards]
    I -- no --> A[Forecaster A / B]
    EC --> U[ProbabilityUpdates]
    U --> A
    A --> D{Material disagreement?}
    D -- yes --> X[Diagnosis / reconciliation]
    D -- no --> S[Configured synthesis]
    X --> S
    S --> QA[QA]
    QA --> FO[ForecastOutput]
    FO --> PC[Public comment]
    FO --> M[Signposts / reforecast monitoring]
```

## Two-forecaster baseline

- Forecaster A — Outside View / Constraint.
- Forecaster B — Mechanism / Change.

They share the ResolutionContract and canonical evidence state but remain separately inspectable before aggregation. Major disagreement triggers diagnosis rather than blind averaging. Aggregation stays configurable.

## Bounded autonomy

Three decision classes are implemented: `HARD_RULE`, `POLICY_GUIDED`, and `OPEN_JUDGMENT`.

Hard rules include strict cutoff, open ForecastRun, p0 before current evidence, schema validity, no secret exposure, and no silent contradiction removal.

## Human participation

Supported modes: `AUTONOMOUS`, `HUMAN_REVIEW`, and `HUMAN_COLLABORATIVE`. Material human interventions remain traceable.

## Public comment contract

Internal trace is separate from public comment. Modes are concise, standard, and extended; standard is the default.

Preferred standard sections:
1. Forecast
2. Outside View
3. Why I Moved From the Prior
4. Key Uncertainty
5. What Would Change My Mind

## Observability-by-design

The runtime exposes stable run/config identifiers and structured references to p0, A/B forecasters, disagreement, EvidenceCards, ProbabilityUpdates, aggregation, HumanInterventions, QA, ForecastOutput, and public comment. It does not implement Room 6 judges.

## Open issues

Exact aggregation, disagreement threshold, model IDs, persistence, and provider selection remain configurable/downstream.
