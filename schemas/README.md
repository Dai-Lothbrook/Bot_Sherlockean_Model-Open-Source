# Canonical schemas (Room 2)

Twelve JSON Schemas (draft 2020-12), version `0.1-re` ("revised after architectural red-team review"). Identifiers use `urn:sherlock:schema:<name>:v0.1-re`.

| File | Object |
|---|---|
| `question_RE.schema.json` | Question as received from a platform |
| `resolution_contract_RE.schema.json` | Resolver-defined target, timing and qualification |
| `forecast_run_RE.schema.json` | One execution of the forecasting procedure |
| `reference_class_RE.schema.json` | Outside-view comparison class |
| `base_rate_RE.schema.json` | Outside-view prior |
| `evidence_card_RE.schema.json` | One atomic unit of evidence with provenance and diagnostic role |
| `hypothesis_RE.schema.json` | Competing explanations, signposts and falsifiers |
| `probability_update_RE.schema.json` | Auditable belief movement |
| `human_intervention_RE.schema.json` | Material human challenge or override with pre/post state |
| `forecast_output_RE.schema.json` | The scoreable forecast Sherlock stands behind |
| `failure_record_RE.schema.json` | Process or operational failure |
| `postmortem_RE.schema.json` | Post-resolution learning record |

**Not included:** the `causal_model` schema. Several schemas reference `causal_model` objects, but its schema file is not part of this release.

Synthetic example instances are in [`../examples/synthetic/`](../examples/synthetic/) and are validated by [`../tests/`](../tests/). Several schemas also embed their own `examples`. Semantic rules that JSON Schema cannot express (for example, quantile ordering) are noted in field descriptions and must be enforced downstream.
