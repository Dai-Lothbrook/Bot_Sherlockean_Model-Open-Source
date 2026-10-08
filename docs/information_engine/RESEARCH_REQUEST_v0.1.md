# ROOM 4A — Research Request v0.1

**Status:** `ROOM 4A = IMPLEMENTED DRAFT`  
**Room 4:** `NOT FROZEN`  
**Canonical status:** operational runtime interface; **not** a Room 2 canonical object.

## Purpose

`ResearchRequest` translates an epistemic information need from Room 3 into an investigation contract that Room 4B can execute without guessing the research objective.

Conceptual handoff:

`Room 3 Skill → information need → ResearchRequest → Room 4B Search / Retrieval`

Room 4A does not search, select providers, read credentials, construct `EvidenceCard`, or change probabilities.

## Input / output contract

Room 3 supplies a decision-relevant information need. Room 4A normalizes it into a typed request carrying:

- request and Question identity;
- optional ForecastRun identity, allowing pre-run resolver research;
- requesting Skill and request type;
- target uncertainty and downstream decision dependency;
- optional links to Hypotheses, ReferenceClasses, and a signpost reference;
- desired information and discriminating observation;
- optional signal class, directional role, and signal priority;
- preferred source families;
- event-time and publication-time scope;
- information cutoff and strict-cutoff state;
- independence requirement;
- observability concerns and coverage risks;
- search mode;
- `retrieval_policy_id`;
- semantic stop and escalation conditions;
- priority and optional Domain Profile identifier.

The output is JSON-serializable for Room 4B, Runtime, later observability, JEV-assisted routing experiments, or optional memory backends.

## Signal taxonomy

Supported `signal_class` values:

- `decisive`
- `accumulative`
- `sentinel`
- `disconfirming`
- `ordinary`
- `unknown`

Supported `directional_role` values:

- `supports_up`
- `supports_down`
- `neutral_or_contextual`
- `unknown`

These fields guide research attention only. They are **not** evidence weights and do not imply probability-point movement.

## Search modes

- `targeted`
- `targeted_then_broaden` — default
- `broad_mapping`
- `resolver_lookup`
- `historical_reference`
- `monitoring_followup`
- `rival_or_falsification`

Room 4A records the research mode but does not implement retrieval behavior.

## Retrieval-policy hook

The default policy reference is:

`staged_6_9_12_15_v0_1`

Room 4A does **not** store source/query/provider budgets. The identifier points downstream to the intended Room 4B staged policy:

1. initial candidate target: up to 6 useful sources;
2. escalate to 9 for meaningful duplication, missing primary source, unresolved contradiction, missing discriminating evidence, or source-family gap;
3. escalate to 12 when material ambiguity remains, credible independent sources disagree, or the environment is noisy/selective/undercovered;
4. exceptional ceiling: 15 useful candidate sources;
5. after 15, stop retrieval for that request and record residual uncertainty.

Only Room 4B may enforce that policy. Room 4A merely carries its identifier and the request-specific semantic escalation condition.

## Source-family guidance

`desired_source_families` is an open preference list rather than a whitelist. Examples include:

- official / primary;
- legal / regulatory;
- official statistics;
- company filing;
- academic;
- specialist analysis;
- credible journalism;
- OSINT;
- market signal;
- Observatory feed;
- historical case memory.

No provider is required or epistemically privileged by Room 4A.

## Temporal discipline

`TimeScope` keeps underlying event time separate from publication time. `information_cutoff` is a separate forecast/backtest boundary.

For strict backtests:

- `strict_temporal_cutoff = true` requires `information_cutoff`;
- publication-time constraints cannot exceed that cutoff;
- downstream Room 4B must exclude/quarantine post-cutoff information rather than silently admitting future knowledge.

Room 4A records the contract; Room 4B enforces retrieval-time leakage controls.

## Coverage / observability

Coverage flags include:

- `undercovered`
- `normally_covered`
- `overcovered`
- `selective_disclosure`
- `institutional_opacity`
- `language_or_geographic_bias`
- `reporting_bias`
- `unknown`

They describe the information environment, not event probability. Media volume must not be converted mechanically into probability.

## Credentials boundary

Room 4A does not access `.env` files or API keys. AskNews/Tavily or any future provider credentials belong only to Room 4B/runtime configuration.

The implementation has no provider-name or API-key field and imports no provider SDK.

## Future hooks

Compatibility is preserved through the generic serialized contract; no mandatory dependency is added for:

- JEV-assisted operational tool routing;
- Graphiti-like temporal world memory;
- Hindsight-like experience/case memory.

Those systems may consume a `ResearchRequest` later but are not part of Room 4A.

## Examples

`examples/research_requests.py` includes:

1. geopolitical strategic question;
2. macroeconomic release;
3. AI regulation / resolver lookup;
4. AI incident / observability monitoring;
5. historical ReferenceClass research;
6. rival/falsification research;
7. strict-cutoff backtest.

## Validation

Validation is deliberately semantic and lightweight:

- required fields must be non-empty;
- datetimes must be timezone-aware;
- list-like identifiers/preferences cannot silently duplicate values;
- strict cutoff requires an explicit information cutoff;
- strict backtests require the strict cutoff state;
- publication constraints may not cross a strict cutoff;
- rival/falsification requests require a discriminating observation;
- monitoring requests require a signpost reference and discriminating observation;
- obviously incompatible request/search-mode combinations are rejected;
- `normally_covered` cannot be combined with contradictory coverage-risk flags.

## Tests

From repository root:

```bash
PYTHONPATH=information_engine/src python -m unittest discover -s information_engine/tests -v
```

The suite also verifies that Room 4A contains no provider/API credential requirement, no retrieval-count budget fields, no `EvidenceCard` creation, and no probability-update field.
