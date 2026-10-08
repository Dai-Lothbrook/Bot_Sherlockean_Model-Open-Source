# SHERLOCK FORECASTING SYSTEM
## ROOM 5B.2 — Model & Tool Registry v0.1

**Status:** `ROOM 5B.2 = IMPLEMENTED DRAFT`

Registry answers **what components are available**. It does not decide when to use them; that belongs to Room 5B.3.

### Models
OpenAI and Kimi families are registered but remain disabled/experimental until exact model IDs are supplied. Roles include primary/secondary forecaster, aggregator, reconciler, judge, summarizer, and miner.

### Tools/backends
Stable/enabled: AskNews, Tavily, Calculator.

Experimental/disabled until configured: Metaculus, Mantic, Mastra, Langfuse, JEV, Graphiti, Hindsight, Observatory.

### Secrets
Registries contain environment-variable **names only** such as `ASKNEWS_API_KEY`, `TAVILY_API_KEY`, `OPENAI_API_KEY`, and `KIMI_API_KEY`. No key values are stored.

### Missing user metadata
Exact OpenAI/Kimi model IDs, context windows, cost/latency classes, and structured-output guarantees remain `TBD`/unknown rather than invented.

### Validation
Checks unique IDs, valid status, disabled handling, fallback references, env-var name syntax, optional metadata tolerance, and secret-looking values.
