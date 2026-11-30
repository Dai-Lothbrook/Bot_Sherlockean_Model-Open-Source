# Sherlock — An Open AI Forecasting System

**A modular, evidence-driven and experimentally evaluated system for probabilistic forecasting.**

Sherlock is an open-source forecasting project designed to investigate how artificial intelligence can produce better probabilistic judgments about real-world events — and how those judgments can be made more transparent, testable, and continuously improvable.

The system brings together forecasting methodology, structured evidence retrieval, reference-class reasoning, causal analysis, multiple forecasting perspectives, and explicit probability updating.

Sherlock is being developed as both a practical forecasting system and an experimental research platform.

## Our Mission

**To build an AI forecasting system capable of producing more accurate, auditable, and adaptive probabilistic judgments than either humans or AI working independently — while continuously improving the forecasting capabilities of the human participants themselves.**

Sherlock is not intended merely to automate predictions.

Our ambition is to build a system that can understand forecasting questions, identify appropriate historical reference classes, establish defensible prior probabilities, investigate current evidence, distinguish competing causal explanations, revise beliefs, and communicate uncertainty transparently.

At the same time, Sherlock is designed to help investigate a broader scientific question: **under what conditions do AI systems make reliable judgments under uncertainty, and where do they systematically fail?**

The project treats forecasting as a setting in which AI judgment can be observed, measured, challenged, and improved.

## Our Philosophy

**Forecasting is not the production of plausible narratives. It is the disciplined transformation of incomplete information into explicit, revisable probabilistic judgments.**

Sherlock is guided by several commitments.

**Evidence before confidence.** The strength of a probabilistic claim should reflect the quality and diagnostic relevance of its supporting evidence. Credible sources are not necessarily informative sources, and multiple reports do not necessarily represent independent confirmation.

**Outside view before inside view.** Forecasts should begin, whenever defensible, with historical reference classes and base rates. Current signals must justify movement away from that initial probabilistic anchor.

**Uncertainty is information.** Disagreement, incomplete evidence, conflicting causal pathways, and distributional tails should be preserved when they remain decision-relevant.

**Reliability before sophistication.** Additional agents, tools, models, and methodological complexity must demonstrate their value rather than being assumed beneficial.



**Learning through controlled experimentation.** Forecasting improvements should emerge from documented failures and successes, reproducible tests, careful measurement, and prospective validation.

Sherlock follows a practical engineering philosophy: study existing methods and open-source systems, adopt reliable components where appropriate, adapt them to explicit requirements, and test whether they genuinely improve performance.

We do not assume that architectural complexity creates forecasting skill.

## The Sherlock Constitution

Sherlock is governed by a methodological Constitution that establishes its non-negotiable principles.

The Constitution defines boundaries for resolution interpretation, evidence handling, uncertainty, provenance, human intervention, system changes, and experimental validation.

Its role is to maintain epistemic consistency as the system evolves. Models, providers, forecasting profiles, and experimental modules may change; the underlying requirements for transparency, reliability, and accountable probabilistic judgment remain stable.

See `docs/architecture/CONSTITUTION.md`.

## Repository Contents

This repository provides selected public components of the Sherlock architecture.

### 1. Governance and Forecasting Method

`docs/architecture/`

Contains the Mission and Philosophy, Constitution, and Forecasting Method.

These documents explain the project's scientific objectives, methodological principles, and forecasting procedure.

### 2. Canonical Schemas

`schemas/`

Defines structured representations for questions, resolution criteria, forecast runs, reference classes, base rates, evidence, hypotheses, probability updates, human interventions, and forecast outputs.

The schemas establish common interfaces across the system.

### 3. Forecasting Skills and Domain Profiles

`skills/` and `profiles/`

Skills define reusable forecasting procedures. Domain Profiles adapt research priorities, evidence requirements, and failure checks to different question families.

Specialization is treated as a testable design choice, not a guarantee of improved accuracy.

### 4. Information Engine

`docs/information_engine/` and the associated implementation in `information_engine/`.

The Information Engine transforms research needs into retrieved sources, processed information, and structured evidence.

Its stages distinguish research requests, retrieval, source processing, and evidence construction.

### 5. Runtime and Orchestration

`docs/runtime/` and the associated implementation in `runtime/`.

The Runtime coordinates forecasting stages, model and tool selection, human participation, probability synthesis, quality assurance, and forecast lifecycle management.

It also exposes structured intermediate outputs that can support later scientific evaluation.

### 6. Examples and Tests

`examples/` and `tests/`

Provide selected demonstrations, synthetic forecasting cases, validation checks, and tests for reusable public components.

### 7. Open-Source References

`open_source_references/`

A curated guide to relevant external forecasting repositories, reusable components, design patterns, and documented integration lessons.

Third-party authorship and licensing remain explicit. External references are not presented as original Sherlock work.

## Sherlock as an Experimental Laboratory

Sherlock is designed to evolve beyond forecast generation.

Its broader research architecture separates three functions:

**Runtime:** executes forecasts and preserves structured outputs.

**Observability and Evaluation:** measures system behavior, identifies failure and success patterns, and studies forecasting judgment.

**Experimental Testing:** compares configurations through controlled tests, perturbations, ablations, historical evaluations, and prospective forecasting.

This enables two complementary research programs: improving AI forecasting itself, and using forecasting tasks to study AI judgment under uncertainty.

## Development Status

**Sherlock is under active development.**

Public documentation, schemas, examples, and available code may represent different stages of implementation and validation. Architectural designs should not be interpreted as evidence that every corresponding integration is operational.

The public repository will expand as components are tested, audited, and prepared for release.

### Current implementation status

| Area | Location | Status |
|---|---|---|
| Mission & Philosophy, Constitution, Forecasting Method | `docs/architecture/` | Published drafts (v0.1, revised); not frozen |
| Canonical schemas | `schemas/` | 13 JSON Schemas (draft 2020-12), validated with synthetic examples. The `causal_model` object is referenced by the schemas but its schema is **not** included yet |
| Skills | `skills/` | **2 of the planned skills** published (probability synthesis / QA; reforecast / learning), as revised drafts. Other skills are not yet published |
| Domain profiles | `profiles/` | 9 draft profiles (generic plus eight specializations); not evaluated |
| Information Engine | `information_engine/`, `docs/information_engine/` | Draft Python code (request → retrieval → source processing → evidence cards) with unit tests. **No live AskNews or Tavily call has been run from this repository** |
| Runtime | `runtime/`, `docs/runtime/` | Small draft package (types, registry validation, routing policy, run-lifecycle state machine). Platform adapters and observability/memory backends are **not implemented** |
| Observability, evaluation, experiments | — | Described in the architecture documents; **not implemented** |
| External components | `open_source_references/` | Documentation only. **No external code is integrated or included**, and none has been tested by this project |

### Running the tests

```bash
pip install jsonschema pyyaml
python -m unittest discover -s tests -v
PYTHONPATH=information_engine/src python -m unittest discover -s information_engine/tests -v
PYTHONPATH=runtime/src python -m unittest discover -s runtime/tests -v
```

Configuration for the optional retrieval providers is documented in `.env.example` (variable names only; never commit real keys).

### License

Sherlock's original content is released under the MIT License (see `LICENSE`). Third-party projects referenced in `open_source_references/` keep their own licenses and authorship; none of their code is distributed here.

## Collaboration

Sherlock welcomes methodological scrutiny, reproducible experiments, forecasting-engineering contributions, and constructive criticism.

The long-term objective is not merely to create a competitive forecasting bot, but to contribute to a more systematic understanding of how human and artificial intelligence can make better decisions under uncertainty.
