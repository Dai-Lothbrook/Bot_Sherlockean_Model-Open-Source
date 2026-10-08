# SHERLOCK FORECASTING SYSTEM
## ROOM 5B.3 — Routing & Orchestration Policy v0.1

**Status:** `ROOM 5B.3 = IMPLEMENTED DRAFT`

Routing answers: **Given the current ForecastRun state, what should Sherlock do next?**

```mermaid
flowchart TD
 Q[Question] --> R{Resolution usable?}
 R -- no --> B[BLOCK]
 R -- yes --> F[Format / Profile / Depth / Human Mode]
 F --> P0{Prior established?}
 P0 -- no --> P[Establish p0]
 P0 -- yes --> N{Need current info?}
 N -- yes --> R4[Delegate ResearchRequest/provider routing to Room 4]
 N -- no --> AB[Forecaster A / B]
 R4 --> E{Evidence sufficient?}
 E -- no --> R4
 E -- yes --> AB
 AB --> D{Material disagreement?}
 D -- yes --> X[Diagnose disagreement]
 D -- no --> S[Synthesis]
 X --> S
 S --> QA[QA]
 QA --> O[Retry / fallback / human gate / block / output]
```

Depth supports `MINIMAL`, `STANDARD`, and `DEEP`; the deepest path is not automatic.

Runtime decisions are tagged `HARD_RULE`, `POLICY_GUIDED`, or `OPEN_JUDGMENT`. Prior-before-current-evidence is a hard rule.

Search-provider selection is not duplicated: Room 5B.3 delegates provider routing to Room 4's ResearchRequest + ToolRouter/Search Policy interface.

Default forecaster roles remain A = Outside View/Constraint and B = Mechanism/Change. Material disagreement requires diagnosis before aggregation. Categories include resolution interpretation, reference class, evidence selection, evidence weighting, causal model, probability translation, and uncertainty/distribution shape.

Human review may be triggered by material disagreement, contradiction, extreme forecast, resolution ambiguity, high value, or structural break. Human involvement is not mandatory for every run.

Reliability precedes information value, which precedes cost/latency. JEV remains optional; native routing always remains available.

Every RoutingDecision exposes decision ID, input state, route, alternatives, policy version, decision class, reason code, and cost/latency metadata hooks.
