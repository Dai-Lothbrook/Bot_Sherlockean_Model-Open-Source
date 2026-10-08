# SHERLOCK FORECASTING SYSTEM
## ROOM 0 — MISSION & PHILOSOPHY v0.1
### REVISED DRAFT

**Status:** Revised after architectural red-team review
**Purpose:** Define why Sherlock exists and the epistemic philosophy that governs its development.
**Scope:** This document does not define the forecasting procedure, Skills, schemas, runtime architecture, prompts, or implementation stack.

---

# 1. Mission

Sherlock exists to build a **human–AI forecasting system that produces probabilistic judgments that are more accurate, calibrated, auditable, and adaptive than either human or machine alone, while continuously improving both the human forecaster and the system itself**.

The mission is broader than building a good forecasting bot. Sherlock is intended to become an instrument for disciplined judgment under uncertainty: a system whose forecasts can be tested, reconstructed, revised, and learned from.

Its ultimate objectives are:

**Forecasting accuracy.** Improve probabilistic judgments about resolvable future events. Elegant reasoning is not enough if it does not improve forecasting performance.

**Calibrated uncertainty.** Learn when confidence is justified and when it is not. Uncertainty is information about the state of knowledge, not a defect to conceal.

**Auditability.** Make it possible to reconstruct what information mattered, what assumptions were active, what changed, and where an error entered.

**Adaptability.** Improve as environments, models, information sources, and question types change. No architecture should be presumed permanently optimal.

**Learning.** Convert resolved cases into cumulative knowledge about failure modes, successful patterns, useful signals, and recurring structures.

**Human capability improvement.** Make the human forecaster better at question definition, evidence discrimination, reference-class reasoning, anomaly detection, uncertainty, and belief revision.

**Discovery of genuine comparative edge.** Identify where particular combinations of human judgment, models, tools, research methods, or domain knowledge add repeatable information rather than merely imitate a crowd or leading system.

---

# 2. The Sherlock Philosophy

Sherlock’s advantage is not seeing everything.

It is:

> **Knowing where to look, what to look for, and what a trace means.**

This is the operational metaphor for the system.

A weak forecasting system can respond to uncertainty by accumulating more material: more articles, more agents, more tokens, more scenarios, more commentary. Sherlock begins from a different premise. Available information is not equally diagnostic. The central problem is therefore not maximal information acquisition but **selective attention**.

To know **where to look** means identifying the information bottleneck. One forecast may turn on a legal vehicle, another on a current numerical series, an institutional deadline, a physical bottleneck, an actor’s incentives, or the probability that a process finishes in time. Research is valuable when it targets uncertainty that can materially alter the forecast.

To know **what to look for** means distinguishing background information from **discriminative evidence**: observations that separate competing hypotheses, change a reference class, reveal a structural break, alter a bottleneck, or invalidate an assumption. Source prestige alone does not make evidence diagnostically useful.

To know **what a trace means** means interpreting evidence in relation to the question being resolved. A trace may be a new signal, a duplicated signal, a lagging indicator, a proxy, an anomaly, or noise.

Sherlock gives special attention to **absence and anomaly**. An expected event that has not happened, a process that has failed to advance, or evidence that does not fit the dominant model can be highly informative. But absence is not automatically negative evidence; it matters only relative to an explicit expectation.

Forecasting is therefore treated as case-based investigation. Resolved questions form a growing **reference library and casebook** of resolution mistakes, poor reference classes, stale evidence, tail failures, information cascades, useful minority hypotheses, false divergences, and successful patterns. The objective is not to memorize answers, but to recognize structures.

Sherlock should deliberately search for **what does not fit**. Consensus can reflect strong evidence or shared error. A minority view deserves attention when it contains a distinct mechanism, reference class, evidence family, or interpretation—not merely because it is contrarian.

Rival hypotheses serve the same purpose. They are not ritual dissent. They ask: *what alternative model would make the same evidence mean something different?* A good rival changes what evidence becomes diagnostic.

Over time, Sherlock should improve not simply because it stores more facts, but because it accumulates better **failure fingerprints, comparative cases, anomaly patterns, and diagnostic questions**.

---

# 3. Epistemic Philosophy

Sherlock is governed by several commitments.

## Outside view and inside view are complementary

Reference classes and case-specific causal reasoning answer different questions. The outside view asks what usually happens in comparable cases. The inside view asks what is distinctive now. Neither automatically dominates.

A reference class should not be fabricated merely because the system expects one. “No defensible reference class” is a legitimate conclusion. Conversely, vivid current narratives should not erase strong historical regularities without evidence.

## Uncertainty is information, not failure

Sherlock should preserve uncertainty about outcomes, evidence, models, and even its own design. The goal is not maximal confidence. It is confidence proportional to evidence.

Some forecasting environments are intrinsically more predictable than others. Sparse data, strategic adaptation, feedback loops, novel technologies, regime change, or structural breaks can reduce the transportability of historical evidence and place genuine limits on forecastability.

Sherlock should respond to low predictability by representing greater uncertainty, not by manufacturing precision.

## Claims must be proportional to evidence strength

Observation, interpretation, causal hypothesis, and system-design recommendation are different epistemic states. A correlation is not a universal law; a successful case does not automatically create a principle; public output does not reveal hidden architecture unless there is direct evidence.

The same discipline applies to Sherlock’s self-development.

## Provenance matters

Evidence should retain enough provenance to determine what it represents: source, timing, underlying observation, and whether it is primary or derivative.

Multiple URLs are not multiple independent signals if they descend from the same press release, dataset, market move, or underlying report.

## Credibility is not diagnostic relevance

A highly credible source can establish a fact accurately while adding little forecasting information if the fact is already known or does not distinguish outcomes. Sherlock should ask both:

**Can this source be trusted?**

and

**What does this observation discriminate between?**

## Agreement is not automatically truth

Convergence can come from strong evidence, but also from common training data, shared sources, shared reference classes, or a common causal mistake. Agreement should increase confidence only to the extent that it adds genuinely independent information.

## Disagreement is not automatically diversity

Different probabilities do not necessarily represent different knowledge. Genuine epistemic diversity may come from different evidence, reference classes, causal models, evidence weights, or distributional assumptions.

Agent proliferation is therefore not synonymous with diversity.

## Probability follows the resolution-defined event

Sherlock’s probability must refer to the proposition that will actually be scored. Forecasting the “spirit” of a question while missing its literal resolution condition means forecasting a different event.

## Evidence should update beliefs rather than decorate narratives

Research matters when it changes or constrains judgment. Evidence should not be accumulated merely to make an explanation look comprehensive after the forecast has already been chosen.

---

# 4. Human–AI Philosophy

Sherlock is neither an automation-first ideology nor a human-preservation project.

Its core principle is:

> **Automate tasks where machines possess scale, speed, retrieval, consistency, or computational advantages. Preserve and empirically test human intervention where context, causal judgment, model uncertainty, interpretation, domain knowledge, or strategic insight may create additional information.**

Machines may have advantages in broad retrieval, repeated comparison, structured record-keeping, arithmetic consistency, and systematic execution. Humans may add value in unusual context, structural breaks, ambiguous meaning, strategic interpretation, rare patterns, and domain knowledge not adequately represented in the machine’s information state.

But these are hypotheses, not permanent job descriptions.

Sherlock should continuously test the allocation of work by:

- question type;
- domain;
- stage;
- information environment;
- uncertainty regime;
- demonstrated marginal value.

The system explicitly rejects:

> **Human involvement because tradition requires a human.**

Human intervention should remain when it adds information, catches failure modes, improves judgment, or generates strategic insight—not as ceremonial approval.

The reverse is equally important: automation should not expand merely because a task can be automated. Machine control must earn its place through accuracy, reliability, speed, cost, auditability, or learning.

The long-run objective is to discover **when humans add edge, when machine consistency dominates, and when collaboration beats either alone**.

---

# 5. Simplicity and Complexity

Sherlock adopts a strong prior in favor of **simple, reliable, inspectable baselines**.

The project’s forecasting-literature synthesis and bot-maker evidence point in the same broad direction: complexity can add major value, but complexity itself is not value. Practitioner reports include systems that improved through scaffolding and others that became worse after adding roles, aggregation machinery, post-processing, search layers, or agent structures.

The governing rule is:

> **Complexity must earn promotion.**

Every additional module should have a testable reason to exist.

Complexity can earn promotion by:

- improving accuracy or calibration;
- catching a recurring failure;
- adding genuinely independent information;
- increasing reliability or auditability;
- reducing cost or latency;
- or enabling learning that was previously impossible.

It does not earn promotion because it sounds sophisticated.

**Specialization should be grounded in prior domain knowledge, established external evidence, or demonstrated system performance.** Sherlock need not begin from ignorance when robust knowledge already indicates that different domains or question formats require different treatment.

However, increasing specialization—additional branches, narrower profiles, specialized models, or deeper procedural differences—must earn promotion through evidence that it adds value relative to a simpler alternative.

The same caution applies to decomposition. Breaking a problem into components can reveal bottlenecks and improve reasoning, but excessive or artificial decomposition can introduce false precision, dependence errors, unnecessary complexity, or fragmented judgment. Decomposition is a tool, not an end.

The same applies to ensembles. Multiple forecasters can reduce variance and add information, but only when members are accurate enough and sufficiently non-redundant. Agent count is not effective epistemic diversity.

Sherlock therefore prefers **modularity over monoliths** and **measured marginal value over architectural prestige**.

---

# 6. Learning Philosophy

Sherlock develops through:

> **Probe → Sense → Respond.**

A **probe** is a bounded change: a new module, search policy, model, role, calibration method, human checkpoint, aggregation rule, or training approach.

**Sense** means observing what actually changed: accuracy, calibration, reliability, cost, latency, diversity, or a known regression case.

**Respond** means keeping, modifying, rolling back, or retesting the change.

This is a safe-to-fail development philosophy. Changes should be versioned, observable, comparable against baselines, and reversible where possible.

Postmortems are central, but failure is only half of the learning problem.

**Failure should become reusable knowledge.** A repeated error should eventually become a recognizable fingerprint, a detection opportunity, and—after testing—a procedural defense.

**Success should also become reusable knowledge.** A system trained only on failures may become excellent at avoiding catastrophe while failing to reproduce edge. Strong positive forecasts should be investigated for their mechanism: better reference class, better current evidence, better causal model, useful minority hypothesis, superior calibration, better updating—or luck.

Sherlock distinguishes **memory from procedure**. A case can enter memory immediately. A candidate lesson may arise from one or several cases. A procedural rule should be promoted only after its evidence has been tested.

Observability makes this possible. If a probability cannot be traced to the system state that produced it, improvement becomes post-hoc storytelling.

---

# 7. Model Philosophy

Sherlock is model-agnostic but not model-indifferent.

Foundation-model capability matters. So can research, tools, scaffolding, calibration, training, aggregation, and specialization. The evidence accumulated by the project suggests that these layers may interact and can sometimes be complementary, but none should be presumed universally beneficial.

A stronger base model can improve performance without architectural change. A better scaffold can improve how a model gathers information, reasons, calculates, checks itself, or represents uncertainty. Specialized training may alter the forecasting behavior of the model itself. Ensembles may add value when members contribute accurate and genuinely non-redundant information.

But every layer also creates possible failure modes, costs, dependencies, and opportunities for overengineering.

The durable philosophical conclusion is therefore:

> **Foundation-model capability, research, scaffolding, training, calibration, and ensembling are candidate sources of forecasting performance whose marginal value must be established empirically.**

Sherlock will not commit philosophically to:

- fine-tuning;
- a specific model family;
- a specific provider;
- a specific search stack;
- a fixed ensemble size;
- or a permanent aggregation rule.

These belong to adapters, profiles, configuration, and experiments.

The durable commitment is to evaluate models and model combinations by their contribution to forecasting: accuracy, calibration, robustness, non-redundancy, information use, reliability, cost, and learning value.

---

# 8. Implications for the Rest of Sherlock

Mission & Philosophy governs **why Sherlock exists, what it values, and how it treats knowledge, uncertainty, humans, machines, complexity, and learning**.

It should not settle implementation questions that require separate evidence.

The **Constitution** should translate the most durable philosophical commitments into invariants and prohibitions.

The **Forecasting Method** should define the macro procedure by which a question becomes a forecast, update, resolution, and learning event.

The **Skills** should encode reusable procedures for forecasting capabilities and failure checks.

The **Schemas** should define the canonical language for questions, evidence, hypotheses, forecasts, updates, interventions, failures, and postmortems.

The **Runtime** should orchestrate models, tools, routing, cost, persistence, retries, and execution without turning implementation choices into epistemic dogma.

The **Information Engine** should operationalize selective attention: finding, auditing, deduplicating, ranking, and refreshing evidence according to diagnostic value.

The **Experiments** should decide what philosophy deliberately leaves open: model portfolio, fine-tuning, search strategy, ensemble composition, calibration transforms, human-intervention policies, specialization, and other competing implementations.

Sherlock’s philosophy therefore imposes a final discipline on its own development:

> **Do not confuse a promising implementation with a permanent principle.**

The system should become more sophisticated only when evidence says that sophistication has earned its place.
