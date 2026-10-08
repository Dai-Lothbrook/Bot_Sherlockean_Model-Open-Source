# ROOM 4B — Search / Retrieval + Search Policy v0.1

**Status:** `ROOM 4B = IMPLEMENTED DRAFT`  
**Room 4:** `NOT FROZEN`

Room 4B consumes a Room 4A `ResearchRequest` and returns normalized candidate retrieval results. It does not build EvidenceCards, infer final common origin, adjudicate contradictions, or update probabilities.

## Providers

- AskNews via `ASKNEWS_API_KEY`
- Tavily via `TAVILY_API_KEY`

Both adapters normalize into `SearchResult`. No secret is stored in results, traces, or repository files.

## Policy

`staged_6_9_12_15_v0_1` is enforced by `StagedRetrievalPolicy`:
6 → conditional 9 → conditional 12 → exceptional 15 → stop.

No request can return more than 15 accepted candidate results.

## Routing

`NativeToolRouter` uses the ResearchRequest to prefer AskNews for current/breaking/geopolitical work and Tavily for resolver/document/institutional/historical work. The second provider is used only for fallback or justified expansion.

`JevToolRouter` is an optional operational routing hook and is not required.

## Source preferences

Profile hints are soft, never whitelists. Russia/Ukraine can recurrently prefer ISW, Reuters, credible official/OSINT sources and The Guardian for secondary corroboration/context. Institutional, macroeconomic, and AI-regulatory profiles similarly favor appropriate primary families without blocking better discoveries.

## Temporal discipline

Strict-cutoff requests quarantine both:
- post-cutoff publication results;
- results whose publication time is unknown.

Quarantined results remain traceable.

## Health report

A lightweight `SearchHealthReport` is emitted after every 20 provider calls and on escalation to tier 12 or 15.

## Future seams

Protocols remain open for:
- JEV-assisted tool routing;
- Graphiti-like historical context;
- Hindsight-like experience memory.

None is mandatory.

## Tests

Tests use injected fake HTTP transports and Mock adapters, so they require no live credentials and make no live provider calls.
