# SHERLOCK FORECASTING SYSTEM
## ROOM 0 — FORECASTING METHOD v0.1
### REVISED DRAFT

**Status:** `v0.1 — REVISED DRAFT` after architectural red-team review. Canonical candidate, not yet frozen.  
**Purpose:** Define Sherlock's macro forecasting method: the stable cognitive and procedural architecture by which a forecasting question becomes an interpretable target, a probabilistic forecast, an updateable forecast state, and eventually a learning case.  
**Scope:** This document defines **what should happen and in what logical relationship**. It does not define prompts, APIs, model providers, search providers, databases, agent counts, calibration formulas, ensemble sizes, or software implementation.

> **Revision note:** this draft has been checked against `MISSION_PHILOSOPHY_v0.1_REVISED.md` and `CONSTITUTION_v0.1_REVISED.md`. The full original forecasting-literature synthesis is still not reproduced inside this document; the Method therefore avoids inventing new literature claims and preserves unresolved empirical choices as downstream experiments or profile decisions.

---

# 1. Purpose and Scope

Sherlock needs a method that is stable enough to organize the rest of the system, but abstract enough to survive changes in technology. The Method is therefore neither a long checklist nor an implementation architecture. It is the **methodological trunk** that determines what epistemic work must occur before Sherlock can responsibly turn a question into a forecast.

The Method answers:

> **Sherlock has just received a forecasting question. What does it do next, and why?**

The answer is a sequence of eight macro stages, supported by two transversal services—**Information Engine** and **Observability**—and followed by a **Reforecasting Loop** and a **Postmortem/Learning handoff**.

The Method deliberately separates three questions that are often confused:

1. **What epistemic work is required?** — answered here.
2. **How should that work be performed repeatedly and reliably?** — answered by Skills.
3. **How is it implemented in software, models, providers, tools, and storage?** — answered by Runtime, Information Engine, Profiles, Schemas, Evals, and configuration.

This separation matters because the forecasting system should be able to replace a model, a search provider, an ensemble architecture, or a calibration transform without redesigning its epistemic anatomy.

---

# 2. Relationship to Mission & Philosophy and Constitution

Mission & Philosophy defines **why Sherlock exists and what kind of epistemic system it is trying to become**. The Constitution defines **the small set of constraints Sherlock should not silently violate**. The Forecasting Method translates those commitments into a coherent forecasting process.

The Method therefore inherits several upstream commitments:

- forecast the resolution-defined proposition rather than the broad story;
- preserve uncertainty rather than manufacture precision;
- distinguish facts, models, and probability judgments;
- preserve provenance and information independence;
- treat community forecasts as evidence rather than authority;
- treat human intervention as an empirical design question rather than a ceremonial requirement;
- keep system changes observable and versioned;
- prefer a simple reliable baseline and require complexity to earn promotion;
- represent genuine limits to forecastability rather than manufacture precision;
- allow evidence-grounded domain/format specialization while keeping deeper specialization revisable;
- learn from both failures and successful edges.

The Method does **not** re-argue those principles. It assumes them and specifies where they matter in the forecasting flow.

Conceptually:

```text
MISSION / PHILOSOPHY
        ↓
CONSTITUTION
        ↓
FORECASTING METHOD
        ↓
SCHEMAS / DATA OBJECTS
        ↓
SKILLS
        ↓
RUNTIME / INFORMATION ENGINE / PROFILES
        ↓
OBSERVABILITY / EVALS / EXPERIMENTS
```

The arrows are not claims about software execution order. They indicate **design authority**: downstream components may implement or specialize the Method, but should not silently redefine it.

---

# 3. Method Design Principles

## 3.1 Resolution precedes forecasting

Meaningful forecasting begins only after Sherlock can state what proposition is actually being forecast. Resolution interpretation is not proofreading at the end; it is the semantic foundation of every later step.

## 3.2 Outside view and inside view remain distinct

Sherlock should ask what normally happens before allowing the current story to dominate, while also examining the case-specific mechanisms that may justify departure from the prior. A base-rate consideration is structurally required; a fabricated base rate is prohibited.

## 3.3 The Method uses a stable trunk with conditional depth

Every question passes through the same broad epistemic anatomy, but not every question deserves the same amount of research, decomposition, scenarios, human review, or ensemble machinery. Required does not mean equally deep.

## 3.4 Information acquisition is transversal

Research is not a single isolated stage. Sherlock may need information while interpreting the resolver, constructing a reference class, testing a causal bottleneck, discriminating between rival hypotheses, monitoring signposts, or reforecasting. The Method asks **what information is needed**; the Information Engine decides **how to acquire and structure it**.

## 3.5 Causal structure should be minimal but explicit

Sherlock should represent how the event could occur, but avoid over-decomposition. A causal representation is useful when it exposes a bottleneck, dependency, pathway, feedback, or conditional probability that changes judgment.

## 3.6 A meaningful alternative must survive the central model

A substantial forecast should preserve at least one serious alternative: not a ritual devil's advocate, but a genuinely different mechanism, reference class, evidence interpretation, or pathway. Full scenario trees are conditional.

## 3.7 Probability movement must be explainable

Sherlock does not need a universal mathematical update equation. It does need a trace from prior to final probability that identifies the material evidence, causal adjustments, uncertainty changes, and major reasons for movement.

## 3.8 Reconcile epistemic mismatch before aggregation

Numerical spread can arise from different resolution interpretations, factual states, causal models, evidence weights, probability translations, or distributions. Sherlock should not average incompatible targets or unresolved factual contradictions.

## 3.9 Forecasts are states, not endpoints

A forecast includes signposts, falsifiers, information gaps, and update triggers. Reforecasting is a continuation of the same case, not a new method invented each time.

## 3.10 Observability is methodological, implementation is downstream

The important state transitions must be reconstructable. How they are logged is a software concern; that they remain reconstructable is a Method requirement.

## 3.11 Routing is initial and revisable

Stage 2 establishes the **initial** Format Adapter, Domain Profile, and Depth Policy. That routing decision is not irrevocable. Later stages may expose a structural break, unresolved target ambiguity, unexpected disagreement, tail risk, or a high-value information gap that justifies deeper analysis.

Sherlock may therefore **escalate or de-escalate depth without changing the eight-stage Method**. Adaptive routing is a control on effort, not a ninth stage.

---

# 4. Trunk + Branch Architecture

Sherlock should avoid a combinatorial forecasting architecture in which every intersection of format and domain becomes a separate method:

```text
Binary-Geopolitics
Binary-Macro
Numeric-Geopolitics
Numeric-Macro
MultipleChoice-AI
...
```

That approach would encourage procedural duplication and make every future domain addition structurally expensive.

Instead Sherlock uses three composable routing dimensions:

```text
FORMAT ADAPTER
      +
DOMAIN PROFILE
      +
DEPTH POLICY
```

Examples:

```text
Numeric Adapter + Macroeconomics Profile + Standard Depth
Binary Adapter + Geopolitics Profile + Deep Research
Multiple-Choice Adapter + AI/Technology Profile + Standard Depth
```

These dimensions do different jobs.

### Format Adapter

The Format Adapter controls what a scoreable uncertainty representation looks like and what format-specific QA is required.

- **Binary:** probability of Yes/No.
- **Multiple Choice:** coherent probability mass across options.
- **Numeric:** a scoreable distribution rather than only a central estimate, including attention to bounds and tails where relevant.

The Format Adapter should not redefine the epistemic trunk.

### Domain Profile

A Domain Profile may encode defensible domain-specific prior knowledge, source families, recurring processes, vocabulary, known data systems, and characteristic failure risks. Possible initial families include:

- Generic;
- Geopolitics;
- Macroeconomics;
- Politics / Institutions;
- AI / Technology;
- possibly Sports.

Profiles are modular and revisable. Sherlock does not need to pretend to be epistemically blank and relearn obvious domain characteristics through repeated failure. At the same time, deeper specialization must remain testable and cannot silently become a different forecasting method.

### Depth Policy

The Depth Policy controls **how much effort** Sherlock allocates to the same methodological trunk. It may respond to:

- expected information value;
- resolution ambiguity;
- volatility;
- strategic/adaptive complexity;
- data richness or sparsity;
- tail risk;
- forecast horizon;
- disagreement;
- uncertainty about the reference class;
- cost and latency constraints;
- importance of the decision environment.

The Method does not set exact thresholds. It establishes a floor: no depth policy may bypass resolution interpretation, base-rate consideration, minimum causal reasoning, probability synthesis, minimum QA, or traceability.

---

# 5. Core vs Conditional Method

## 5.1 Structurally required

Every forecasting question should pass through some version of:

1. Question + Resolution Interpretation
2. Question Typing + Routing
3. Prior / Base-Rate / Outside View
4. Minimum Causal Model
5. Meaningful Alternative / Scenario Contrast
6. Probability Synthesis
7. Minimum QA, with Reconciliation when applicable
8. Forecast + Update Triggers

These stages are structural, not equally deep.

A simple, data-rich binary question may pass through some stages quickly. A long-horizon strategic question may require substantial research, multiple reference classes, deeper decomposition, scenario analysis, human review, or multiple forecasters.

## 5.2 Conditional depth

Possible expansions include:

- extensive decomposition;
- multiple reference classes;
- large scenario trees;
- deep OSINT research;
- code execution;
- statistical modeling;
- multiple forecasters;
- ensemble aggregation;
- critic/adjudicator passes;
- human review;
- formal recalibration;
- extensive adversarial analysis;
- specialized domain models.

Conditional depth is an **escalation capability**, not the default definition of rigor. Sherlock should be able to become more sophisticated without requiring maximum sophistication on every question.

Depth may also be **revisited during the run**. If later analysis reveals an unresolved ambiguity, weak transportability, structural break, material disagreement, tail-sensitive distribution, or high-value information gap, the Runtime may escalate the Depth Policy and reopen the affected stages rather than restart the Method from zero.

---

# 6. The Eight Macro Stages

## STAGE 1 — Question + Resolution Interpretation

### Purpose

Transform raw platform wording into an explicit forecast target before meaningful prior construction or causal reasoning begins.

### Core Questions

- What exactly resolves this question?
- What is the exact entity, event, metric, geography, product, institution, or legal vehicle?
- Which deadline, effective date, publication date, or duration condition matters?
- What counts and what explicitly does not count?
- Are there multiple valid resolution pathways?
- Does the headline suggest a broader phenomenon than the literal resolver measures?
- Are any verbs, thresholds, equivalence concepts, or source rules ambiguous?
- What assumptions remain unresolved?

### Inputs

- raw `Question`;
- title and description;
- resolution criteria;
- fine print;
- named resolution sources;
- dates and timezone;
- current platform state.

The Information Engine may be invoked to clarify named sources, legal vehicles, metric definitions, historical question state, or resolver identity.

### Procedure

1. Preserve the raw wording rather than replacing it with a summary.
2. State the literal resolving event in one sentence.
3. Separate the broad phenomenon from the scored proxy.
4. Identify qualifying and excluded entities/events.
5. Identify threshold, geography, time, duration, and publication/effective-date semantics.
6. Enumerate multiple valid pathways when the resolver permits them.
7. Identify near-miss cases that might feel substantively relevant but should not resolve the question.
8. Surface ambiguity explicitly.
9. Where ambiguity cannot be eliminated, record the interpretation Sherlock will use and its uncertainty rather than silently pretending the criterion is clear.

### Output

Primary conceptual output: `ResolutionContract` linked to the immutable `Question`.

The contract should be rich enough downstream to distinguish literal target, inclusions/exclusions, timing semantics, edge cases, and unresolved assumptions without creating a new object beyond Room 2's existing data language.

### Gate

**Resolution Gate:** the forecast may proceed only if the target is sufficiently interpretable for a meaningful probability judgment, or if the remaining ambiguity has been explicitly represented.

Ambiguity does not always require stopping. Silent ambiguity is the prohibited state.

### Conditional Expansion

Escalate when questions involve:

- law, litigation, appointments, or formal institutional procedure;
- named legislative or regulatory vehicles;
- ambiguous product equivalence;
- numeric series with unit/source ambiguity;
- event-versus-publication timing;
- multiple paths to resolution;
- platform assumptions that differ from ordinary language.

### Failure Modes

- forecasting the broad phenomenon instead of the resolver;
- using a related bill, product, metric, or event as if equivalent;
- ignoring exclusions or effective-date conditions;
- confusing event occurrence with publication;
- assuming criteria are unambiguous because they are formally written;
- failing to enumerate independent resolution pathways;
- mistaking an unresolved question for an already-resolved one.

### Handoff

Pass the `Question` and `ResolutionContract` to Stage 2. All later information requests and probability statements refer to this contract.

---

## STAGE 2 — Question Typing + Routing

### Purpose

Characterize the forecasting problem enough to select the appropriate Format Adapter, Domain Profile, and Depth Policy without creating a separate Method for every category.

### Core Questions

- What output format is required?
- What domain knowledge is likely relevant?
- What is the horizon?
- Is the information environment data-rich or data-sparse?
- Is the environment stable, volatile, strategic, or adaptive?
- Is the event dominated by a process, actors, statistical regularity, or some mixture?
- How available and transportable are reference classes likely to be?
- How serious is resolution-definition risk?
- What is the expected value of deeper research or additional analysis?

### Inputs

- `Question`;
- `ResolutionContract`;
- initial metadata available from the platform or profile layer.

### Procedure

Assign composable routing dimensions rather than a monolithic class:

1. **Format:** Binary / Multiple Choice / Numeric.
2. **Domain:** one primary profile plus optional secondary tags.
3. **Horizon:** short, medium, long, or continuous measure appropriate to the profile.
4. **Information regime:** data-rich / data-sparse / mixed.
5. **Volatility:** degree to which the current state can change rapidly.
6. **Strategic/adaptive environment:** whether actors react to each other, forecasts, policy, or new information.
7. **Base-rate availability:** likely strong / weak / uncertain.
8. **Resolution-definition risk:** ordinary / elevated / high.
9. **Depth policy:** initial minimum defensible depth consistent with expected information value and risk.
10. **Escalation conditions:** identify conditions that would justify reopening routing at greater or lower depth.

The Method does not require these exact labels to become schema enums. It requires the routing logic to represent these distinctions conceptually. Stage 2 performs the initial routing; later stages may revise Depth Policy when new information changes the expected value of additional work.

### Output

Routing decisions stored as part of `ForecastRun` and/or question metadata:

- selected Format Adapter;
- selected Domain Profile;
- selected initial Depth Policy;
- relevant risk tags;
- initial information needs;
- candidate escalation conditions.

No new canonical `RoutingPlan` object is required in v0.1.

### Gate

**Routing Coherence Gate:** the selected branch must be compatible with the resolution contract and required output format.

A numeric question cannot silently fall into a binary-only probability representation. A data-sparse strategic question should not be treated as if it were a routine time-series problem merely because both are “macro.”

### Conditional Expansion

More detailed profile logic may later incorporate:

- institutional process archetypes;
- market microstructure;
- epidemiological recurrence;
- conflict escalation;
- model-release dynamics;
- sports competition structure;
- decision-critical cost/loss asymmetry.

These are profile questions, not new Method stages.

### Failure Modes

- combinatorial branch explosion;
- topic similarity mistaken for mechanism similarity;
- using one generic numeric workflow for all numeric questions;
- deep-research routing by prestige or personal interest rather than expected information value;
- treating a cheap or “boring” question as exempt from minimum audit;
- domain profile silently embedding an answer rather than a prior structure.

### Handoff

Stage 2 activates the relevant adapters/profiles and passes the case to Stage 3 with an explicit initial depth expectation. Later stages may trigger an adaptive depth checkpoint without changing format/domain identity unless the underlying diagnosis itself was wrong.

---

## STAGE 3 — Prior / Base Rate / Outside View

### Purpose

Establish what would be expected before overweighting the current narrative, while preserving the possibility that no defensible empirical reference class exists.

### Core Questions

- What class of comparable events could anchor this forecast?
- What historical frequency or distribution exists?
- Are there multiple plausible reference classes?
- Which similarities make transfer defensible?
- Which differences reduce transportability?
- Are there regime changes or structural breaks?
- How strong should the prior be relative to current case-specific information?
- If no class is defensible, what does that imply for uncertainty?

### Inputs

- `ResolutionContract`;
- routing/profile information;
- relevant historical information requested from the Information Engine;
- existing casebook/reference libraries where available.

### Procedure

1. Generate plausible reference classes by process/mechanism rather than superficial topic label.
2. Define inclusion and exclusion logic.
3. Retrieve historical frequency/distribution when available.
4. Compare more than one plausible class when selection itself is uncertain.
5. Assess transportability dimensions.
6. Identify structural breaks, regime changes, selection bias, and sample limitations.
7. Choose a primary prior, retain secondary classes where materially informative, or explicitly conclude:

   `NO DEFENSIBLE REFERENCE CLASS`

   or

   `WEAK / LOW-TRANSPORTABILITY PRIOR`.

8. Preserve the base rate as a starting state rather than the final forecast.

### Output

- `ReferenceClass` object(s);
- `BaseRate` object;
- explicit confidence/transportability assessment;
- or an explicit no-class state without fabricated numbers.

### Gate

**Reference-Class Integrity Gate:** no reference class should be used merely because the Method requires consideration of one.

A class without a defensible denominator, mechanism, or transfer rationale must be discounted or rejected.

### Conditional Expansion

Expand when:

- multiple classes disagree materially;
- sample sizes are small;
- the environment appears to have structurally changed;
- the question is strongly recurring/institutional;
- historical resolved platform questions provide informative analogues;
- numeric outcomes require distributional rather than binary priors.

### Failure Modes

- reference-class theater;
- broad topical analogy without mechanism fit;
- small-N false precision;
- structural-break blindness;
- base rate treated as the answer;
- post hoc class selection to rationalize a desired probability;
- forcing a number when evidence supports only a weak qualitative prior.

### Handoff

Pass the prior state into Stage 4. The later forecast should be able to explain why it remained near or moved away from this prior.

---

## STAGE 4 — Causal Model

### Purpose

Represent the minimum explanatory structure required to understand how the resolver-defined event could occur and what currently drives or inhibits it.

For process-heavy or strategic questions, that structure may be explicitly causal: actors, mechanisms, bottlenecks, constraints, pathways, and feedbacks. For highly data-rich statistical questions, the most useful representation may instead be a compact generative/statistical structure—trend, seasonality, regime, lag, measurement process, and known drivers—without inventing a causal story the evidence does not support.

This stage absorbs what earlier versions sometimes separated into decomposition, drivers, inhibitors, actors, pathways, bottlenecks, constraints, and feedbacks.

### Core Questions

- What must happen for the event to resolve in each direction?
- What are the decisive bottlenecks or dependencies?
- Which actors matter, and what can they actually do?
- Which constraints or feedbacks shape the path?
- Where are the causal uncertainties?
- Can a useful factorization reduce confusion?
- What information would discriminate among pathways?

### Inputs

- `ResolutionContract`;
- `ReferenceClass` / `BaseRate` state;
- current evidence requested through the Information Engine;
- Domain Profile priors and process knowledge.

### Procedure

1. State the central mechanism or statistical/generative structure in compact form.
2. Identify decisive drivers and inhibitors only to the degree they are evidentially justified.
3. Identify prerequisites and bottlenecks.
4. Map actor choices where the environment is strategic/adaptive.
5. Add dependencies or feedbacks that materially affect probability.
6. Decompose only when factorization improves reasoning.
7. Attach current evidence to the nodes or links it actually informs.
8. Mark major causal uncertainty rather than filling it with prose.

A useful factorization for some deadline questions may be:

```text
P(process completes before deadline)
×
P(outcome | completion)
```

For other questions, this decomposition would be artificial. The Method requires a **minimum causal representation**, not mandatory mathematical factorization.

### Output

`CausalModel` containing enough structure to identify:

- target;
- material drivers/inhibitors;
- decisive bottleneck(s);
- prerequisite or alternative pathways;
- important dependencies;
- linked evidence;
- scope and limitations.

### Gate

**Explanatory Sufficiency Gate:** Sherlock should be able to state why the forecast could resolve each way and identify the major bottleneck(s), statistical structure, or uncertainty sources relevant to the final probability.

This is a sufficiency gate, not a demand for a complete causal graph of the world. A data-rich question should not be forced into causal storytelling when a validated statistical structure is more appropriate.

### Conditional Expansion

Deepen for:

- path-dependent institutional events;
- strategic actors;
- negotiations or conflict;
- policy passage;
- technical deployment chains;
- multi-stage legal processes;
- strongly nonlinear numeric outcomes;
- feedback-rich systems.

### Failure Modes

- over-decomposition;
- treating every correlated variable as causal;
- enumerating many drivers without identifying the bottleneck;
- replacing a causal model with narrative chronology;
- double counting dependent pathways;
- false precision from multiplying poorly estimated subcomponents;
- embedding the final probability inside the model before evidence is evaluated;
- inventing causal explanations where the evidence supports only statistical structure.

### Handoff

The central model passes to Stage 5, which challenges it with a meaningful alternative and derives discriminative signposts/falsifiers.

---

## STAGE 5 — Scenario Contrast + Rival Hypotheses

### Purpose

Protect Sherlock from tunnel vision by preserving at least one meaningful alternative to the central model and identifying observations that would distinguish them.

### Core Questions

- What is the strongest alternative mechanism or pathway?
- What assumption would need to fail for the central model to be wrong?
- Does a different reference class imply a materially different forecast?
- Does the same evidence support a different causal interpretation?
- Which future observation would strengthen the alternative?
- What would falsify the central model?

### Inputs

- `CausalModel`;
- current evidence state;
- alternative reference classes if retained;
- diagnosis/routing information;
- material disagreement from any independent forecaster or human reviewer.

### Procedure

Every forecast receives an **Alternative Check**.

For a substantial forecast:

1. State the central pathway/model.
2. State the strongest meaningful alternative.
3. Explain what makes the alternative plausible.
4. Identify at least one discriminating observation or signpost.
5. Identify a major falsifier for the central model where possible.
6. Ask the Information Engine for targeted gap-fill research if the rivalry exposes a high-value unknown.

For a genuinely mechanical or trivial question, the system may record:

`NO MATERIAL RIVAL IDENTIFIED`

rather than manufacture fake disagreement. The reason should remain traceable.

A rival hypothesis must differ in at least one material dimension:

- mechanism;
- reference class;
- evidence interpretation;
- causal structure;
- pathway;
- distributional regime.

A numerically different forecast produced from the same model is not, by itself, a rival hypothesis.

### Output

Existing Room 2 objects are sufficient:

- `Hypothesis` objects typed as main/rival/scenario/minority;
- scenario/pathway components inside `CausalModel` where useful;
- signposts and falsifiers associated with hypotheses and later update triggers.

No separate canonical `Scenario` or `Signpost` object is required at v0.1.

### Gate

**Alternative Check Gate:** before finalization, Sherlock must either preserve at least one serious way the central model could fail or explicitly record that no material rival was identified for a mechanical/trivial case.

High-confidence forecasts deserve a stronger challenge. The gate must not manufacture fake complexity.

### Conditional Expansion

Full scenario analysis is appropriate when:

- multiple pathways carry substantial probability mass;
- actors are strategic/adaptive;
- timing creates regime changes;
- numeric outcomes may be multimodal;
- tail scenarios matter materially;
- strong internal or external disagreement remains unexplained;
- consensus is tight but effective diversity is low.

### Failure Modes

- ritual contrarianism;
- three-scenario boilerplate regardless of question;
- multiple scenarios with the same underlying mechanism;
- preserving an outlier caused only by factual error;
- suppressing a minority view merely because it is numerically distant;
- generating signposts unrelated to actual probability movement.

### Handoff

Stage 5 passes central/rival models, evidence needs, signposts, and falsifiers into Stage 6 for probability synthesis.

---

## STAGE 6 — Probability Synthesis

### Purpose

Convert the prior, current information, causal model, scenario structure, and residual uncertainty into a coherent scoreable probability or probability distribution.

This is the point where Sherlock must become numerically explicit without pretending to possess more precision than the evidence supports.

### Core Questions

- What was the starting prior?
- What material evidence should move it?
- In which direction does each material update point?
- Which causal features justify departure from the outside view?
- Did uncertainty narrow, widen, or become multimodal?
- How much uncertainty remains unresolved?
- What output representation is required by the Format Adapter?

### Inputs

- `BaseRate` / prior state;
- `EvidenceCard` set accumulated transversally;
- `CausalModel`;
- `Hypothesis` / scenario contrast;
- Domain Profile;
- Format Adapter;
- any explicit human judgment or model-generated candidate estimates permitted by the configured intervention mode.

### Procedure

Sherlock conceptually moves through:

```text
PRIOR / BASE RATE
      +
CURRENT EVIDENCE
      +
CAUSAL MODEL
      +
SCENARIO / RIVAL STRUCTURE
      +
RESIDUAL UNCERTAINTY
      ↓
FINAL PROBABILITY OR DISTRIBUTION
```

The Method does **not** require these components to be mechanically additive.

It does require an inspectable translation:

1. record the starting prior or no-prior state;
2. identify material evidence and its diagnostic role;
3. check whether apparently separate evidence items share an underlying source, mechanism, or information event;
4. avoid double counting evidence already represented in the prior, reference class, or another correlated signal;
5. distinguish genuinely new information from evidence that was already anticipated;
6. record the direction of important updates;
7. record major causal/statistical adjustments or structural-break considerations;
8. distinguish changes to central tendency from changes to uncertainty/tails where relevant;
9. state remaining information/model uncertainty;
10. produce a format-appropriate forecast.

### Format-specific synthesis

**Binary**  
Produce one probability for the resolver-defined event.

**Multiple Choice**  
Produce a coherent normalized distribution across all eligible options. Probability mass is a system, not a set of independent binary guesses.

**Numeric**  
Produce a scoreable probability distribution. Central estimates should be derived from the distribution, not used as a substitute for it. The Numeric Adapter should preserve relevant bounds, tails, and multimodality where the active representation allows it.

### Output

- `ProbabilityUpdate` sequence or material update ledger;
- candidate `ForecastOutput` containing raw/pre-adjustment forecast state;
- explicit residual uncertainty and major assumption notes.

### Gate

**Probability Coherence Gate:** the final output must be compatible with the resolution contract, question format, and uncertainty represented by the analysis.

Sherlock should be able to answer: **Why is this number different from the prior?**

### Conditional Expansion

Possible expansions include:

- multiple independent candidate forecasts;
- numerical simulation;
- code-assisted distribution construction;
- formal calibration transforms;
- statistical models;
- prediction-market/community comparison;
- explicit utility/cost-loss analysis if the application requires it.

These are not universal requirements.

### Failure Modes

- arbitrary percentage-point movement;
- narrative confidence without numerical coherence;
- false Bayesian precision;
- ignoring a weak/no-reference-class state;
- point-estimate-first numeric reasoning;
- incomplete multiple-choice mass;
- hidden tail assumptions;
- double counting derivative or correlated evidence;
- treating anticipated information as a full fresh update;
- evidence used rhetorically but not reflected in probability;
- post hoc number selection followed by explanatory decoration.

### Handoff

Candidate forecasts move to Stage 7 for mandatory minimum QA and, when applicable, reconciliation before finalization.

---

## STAGE 7 — QA + Conditional Reconciliation

### Purpose

Ensure that every forecast is epistemically coherent and operationally valid, while applying reconciliation only when multiple analyses, candidate forecasts, or material conflicts actually exist.

**Minimum QA is mandatory. Reconciliation is conditional.**

### Core Questions

- Are all analyses forecasting the same target proposition?
- Are decisive factual claims compatible?
- If forecasts disagree, what kind of disagreement is it?
- Is the distribution valid and scoreable?
- Are tails or bounds obviously incoherent?
- Did a human or machine override occur, and is it traceable?
- Is any post-processing empirically justified for this configuration?

### Inputs

- candidate `ForecastOutput`(s);
- `ResolutionContract`;
- evidence state;
- `CausalModel` / `Hypothesis` set;
- optional ensemble/member forecasts;
- optional community/market comparator;
- calibration history where available;
- intervention record where applicable.

### Procedure

When multiple forecasts or analyses exist, reconciliation proceeds in this conceptual order. If only one candidate forecast exists and no material conflict is detected, Sherlock skips the reconciliation-specific steps and proceeds directly to mandatory QA:

### 1. Target equivalence

Verify that all components refer to the same resolver-defined proposition and conditioning assumptions.

Do not average forecasts that answer different questions.

### 2. Fact reconciliation

Identify incompatible high-impact factual claims. Resolve them against authoritative/current evidence where possible; otherwise preserve explicit factual uncertainty.

### 3. Disagreement typing

Distinguish:

- FACT disagreement;
- MODEL disagreement;
- EVIDENCE-WEIGHT disagreement;
- PROBABILITY-TRANSLATION disagreement;
- DISTRIBUTION disagreement;
- and, where relevant, RESOLUTION or SOURCE disagreement.

Numerical spread alone is not an epistemic category.

### 4. Aggregation if justified

If estimates are genuinely combinable, apply the configured aggregation method. The Method does not constitutionalize mean, median, logit averaging, stacking, or any other rule.

### 5. Mandatory Minimum QA

Every forecast receives:

- resolution consistency check;
- output-format validity;
- probability normalization where relevant;
- obvious factual-contradiction scan;
- scoreability check;
- distribution/tail sanity where relevant;
- unit/date/timezone sanity where relevant;
- operational completeness check;
- provenance/version completeness sufficient for reconstruction.

### 6. Conditional calibration/post-processing

Formal recalibration, clipping, extremization, de-extremization, statistical adjustment, or advanced critics may be applied only under the configured experimental/validated policy. The Method deliberately does not make any of them mandatory.

### Output

- reconciled/final candidate `ForecastOutput`;
- QA state inside `ForecastRun`;
- `HumanIntervention` record if an override occurred;
- `FailureRecord` if a material failure is detected;
- member/disagreement trace if multiple forecasts exist.

No new `Reconciliation` object is required in v0.1 unless later implementation experience shows a need.

### Gate

**Minimum QA Gate:** no forecast becomes final unless it is resolution-consistent, format-valid, scoreable, operationally complete, and free of unresolved high-impact contradiction that has been silently ignored.

### Conditional Expansion

Escalate when:

- ensemble members disagree sharply;
- community and Sherlock diverge materially;
- confidence is extreme;
- numeric tails drive score sensitivity;
- multiple factual worlds remain plausible;
- calibration history suggests systematic bias;
- human review is triggered by profile policy.

### Failure Modes

- averaging different resolution targets;
- averaging one factual error with one correct estimate;
- treating more agents as more independent evidence;
- suppressing a mechanism-distinct minority view;
- overreacting to community consensus;
- static recalibration applied to a changed model/configuration;
- automatic clipping of sincerely extreme but well-supported beliefs;
- technically valid output that cannot be persisted or submitted.

### Handoff

The validated forecast passes to Stage 8 for final state preservation and update-trigger definition.

---

## STAGE 8 — Forecast + Update Triggers

### Purpose

Finalize a forecast as an **updateable state** rather than a terminal number.

### Core Questions

- What is the current forecast?
- What assumptions are decisive?
- What evidence would materially raise or lower it?
- What would falsify the central model?
- What important information remains missing?
- What future event, release, threshold, or elapsed time should trigger reconsideration?

### Inputs

- validated `ForecastOutput`;
- hypotheses and causal model;
- evidence state;
- signposts/falsifiers from Stage 5;
- unresolved information gaps;
- configured monitoring/profile policy.

### Procedure

Persist the forecast together with:

- scoreable uncertainty representation;
- decisive assumptions;
- important signposts;
- major falsifiers;
- known information gaps;
- update triggers;
- current evidence cutoff;
- model/profile/configuration identity;
- human intervention state if relevant.

The forecast should identify **what would make Sherlock change its mind**.

This does not imply that every trigger automatically changes probability. A trigger initiates a new assessment; the new information may turn out to be noise.

### Output

Final `ForecastOutput` linked to its `ForecastRun`, plus monitoring/update-trigger metadata sufficient to support a future linked run.

### Gate

**Forecast Completeness Gate:** a forecast is not methodologically complete unless it is scoreable, traceable, and updateable.

### Conditional Expansion

Possible additions include:

- scheduled monitoring cadence;
- automated data watches;
- community-movement monitoring;
- human notification;
- event-specific signpost dashboards;
- high-exposure tournament review policies.

These belong downstream in Runtime, Observability, Profiles, and Experiments.

### Failure Modes

- final number without update logic;
- signposts unrelated to the causal model;
- every new article treated as a trigger;
- unversioned overwrite of the previous forecast;
- stale forecast retained despite a material trigger;
- update trigger defined so broadly that the system constantly reforecasts without information gain.

### Handoff

The completed run enters monitoring and, eventually, either the Reforecasting Loop or the Postmortem/Learning handoff after resolution.

---

# 7. Format Adapter / Domain Profile / Depth Policy

The three routing dimensions interact with the eight stages but do not replace them.

## 7.1 Format Adapter

The Format Adapter modifies the **representation and validation** of uncertainty.

### Binary Adapter

Must preserve:

- a coherent probability of the resolver-defined event;
- explicit handling of conditional/deadline structure when relevant;
- binary scoreability.

### Multiple-Choice Adapter

Must preserve:

- mutually coherent option definitions;
- normalized mass across all eligible options;
- attention to “Other,” residual, or composite categories;
- option-specific resolution interpretation where needed.

### Numeric Adapter

Must preserve:

- exact measurement series/unit/source;
- a scoreable distribution;
- plausible bounds;
- relevant tails;
- attention to regime changes or multimodality where material.

The Method does not choose the numerical distribution representation. That remains a downstream design/experiment question.

## 7.2 Domain Profile

A Domain Profile may modify:

- initial vocabulary and entities;
- likely source families;
- known institutional structures;
- common reference classes;
- recurring causal mechanisms;
- typical horizon/lag patterns;
- domain-specific failure checks;
- meaningful update signals.

A Domain Profile must not silently encode the final answer or bypass the universal trunk.

## 7.3 Depth Policy

A Depth Policy allocates effort across the same Method. It may expand:

- research breadth/depth;
- number of reference classes;
- decomposition depth;
- rival-hypothesis exploration;
- number of candidate forecasts;
- human review;
- code/statistical modeling;
- monitoring intensity.

The Method does not specify an exact number of depth tiers or numerical routing thresholds. Those belong to profile/runtime experimentation.

---

# 8. Information Engine Interface

The Information Engine is a **transversal service**, not one of the eight macro stages.

The Method repeatedly asks:

> **What information do we need to make the next epistemic decision?**

The Information Engine answers:

> **How do we acquire, validate, deduplicate, structure, and refresh that information?**

It may be invoked to support:

- resolution interpretation;
- historical/base-rate research;
- current-state research;
- data retrieval;
- OSINT;
- source verification;
- causal-model construction;
- rival-hypothesis discrimination;
- signpost monitoring;
- reforecasting.

Historical and current information belong to the same general architecture even if their source families and retrieval strategies differ.

The Method expects the Information Engine to return structured evidence compatible with Room 2's `EvidenceCard` concept, preserving where relevant:

- claim;
- source/provenance;
- timestamp/recency;
- source role;
- primary vs derivative status;
- independence cluster;
- diagnostic relevance;
- credibility/reliability;
- contradiction state;
- connection to resolver, causal model, or hypothesis.

The Method deliberately does **not** decide:

- which provider performs search;
- whether retrieval is agentic or pipeline-based;
- how many queries run;
- ranking algorithm;
- embedding model;
- cache design;
- deduplication technology;
- source-tier numeric weights.

Those choices belong to the Information Engine and Experiments.

### Information gap logic

Research should respond to **information gaps** rather than link accumulation. A useful loop is conceptually:

```text
current model / prior
→ identify decision-relevant unknown
→ request evidence
→ validate and integrate evidence
→ ask whether the uncertainty was reduced or reframed
→ stop or request targeted follow-up
```

This is compatible with iterative/agentic search when useful but does not require an agent framework.

### Stopping principle

The Method should stop expanding research when the expected diagnostic value of another search is low relative to time, cost, or latency. Exact stopping thresholds remain downstream.

---

# 9. Reforecasting Loop

Reforecasting is not a separate forecasting philosophy. It is the same case moving through time with a prior state.

Conceptually:

```text
t0 forecast
    ↓
signposts / triggers
    ↓
monitoring
    ↓
new information
    ↓
material change or noise?
    ↓
update information state
    ↓
new ForecastRun
    ↓
record WHY probability changed
```

## 9.1 Trigger types

A reforecast may be initiated by:

- scheduled checkpoint;
- material new evidence;
- resolver-status change;
- data release;
- threshold crossing;
- signpost/falsifier activation;
- contradiction discovered;
- material community/market movement;
- staleness review;
- human request.

The Method does not decide which triggers are automated.

## 9.2 Reforecast procedure

1. Load the prior `ForecastRun` and its lineage.
2. Identify the trigger.
3. Determine whether the trigger changes the relevant information state or is merely repeated/noisy coverage.
4. Re-open only the affected stages unless the trigger invalidates the entire model.
5. Update reference class, causal model, rival hypothesis, or evidence state when warranted.
6. Produce a new probability/distribution.
7. Record the pre → post change and why it occurred.
8. Run mandatory minimum QA again and reconciliation only if the updated run contains multiple candidate forecasts or material conflicts.
9. Preserve the old run.

Room 2's decision to model reforecasting as a **new `ForecastRun` linked by `parent_run_id`** remains methodologically coherent. A separate top-level `Reforecast` object is not required by this draft.

## 9.3 Update discipline

Not every new article justifies a probability movement. Sherlock should ask:

- Is the information genuinely new?
- Is it independent?
- Does it affect the resolver, prior, causal model, or scenario weights?
- Was it already anticipated?
- Does it change uncertainty even if the central estimate stays stable?

The method values stable beliefs when the evidence is repetitive and meaningful updates when the information state changes.

---

# 10. Observability and Learning Handoff

Observability is also transversal. It does not begin after resolution.

Every relevant `ForecastRun` should be reconstructable at the level of important epistemic state:

```text
QUESTION
→ assumptions / resolution interpretation
→ routing
→ prior / reference class
→ evidence
→ causal model
→ rival / scenario contrast
→ material updates
→ probability / distribution
→ reconciliation / interventions
→ final forecast
→ reforecast lineage
→ outcome
→ postmortem
```

The Method does not prescribe technical logging. It requires that the important transformations not disappear.

## 10.1 What must remain reconstructable

At minimum:

- which proposition Sherlock thought it was forecasting;
- what prior/reference class it used or rejected;
- which evidence materially influenced the forecast;
- what central and rival models were active;
- why probability moved;
- what human intervention or override occurred;
- which model/profile/configuration produced the run;
- what final forecast was exposed/submitted;
- what later triggered reforecasting.

## 10.2 Postmortem after resolution

After resolution, Sherlock investigates the forecast as a case. The Method requires the handoff, but leaves detailed scoring/judges/dashboards to Evals and Observability.

The postmortem should evaluate the process using the information that was reasonably available **at forecast time**, not by treating the realized outcome as proof that the prior reasoning was correct or incorrect. One resolved event is evidence about a forecast, not a complete calibration verdict.

The postmortem should distinguish, where possible:

- correct through good process;
- correct partly through luck;
- wrong because of identifiable process failure;
- wrong despite a defensible process;
- low-predictability/noisy outcome;
- operational failure.

The case should ask what it teaches about:

- question interpretation;
- reference class;
- evidence quality/relevance;
- causal reasoning;
- rival hypotheses;
- probability translation;
- distribution/tails;
- routing/profile;
- human intervention;
- operational execution.

Room 2's `Postmortem` and `FailureRecord` objects are sufficient conceptual homes for these outputs.

## 10.3 Learning handoff

The Method preserves the distinction:

```text
CASE
→ candidate lesson
→ experiment / regression test
→ evidence of recurrence or value
→ possible procedural change
```

A case can enter memory immediately. A Skill or Method rule should not mutate silently because one case resolved badly or brilliantly. The realized outcome should not retroactively erase ex ante uncertainty or turn a low-probability outcome into evidence that the forecast necessarily had bad process.

Successful cases should be harvested as deliberately as failures. The system should learn not only how to avoid catastrophic errors but also how to reproduce genuine edge.

---

# 11. Structural / Procedural / Parametric Change

Sherlock should distinguish three classes of system change because they have different governance consequences.

## 11.1 Structural change

A structural change alters the Method's fundamental anatomy, canonical data relationships, or major stage relationships.

Examples:

- adding/removing a macro stage;
- changing the meaning of a core object;
- turning Information Engine from transversal service into a mandatory serial stage;
- replacing the trunk + branches architecture with incompatible domain-specific methods.

Structural changes should be rare because they can propagate into Schemas, Skills, Runtime, tests, observability, documentation, and historical comparability.

## 11.2 Procedural change

A procedural change modifies **how an existing stage is executed** without changing the Method's anatomy.

Examples:

- a better reference-class selection procedure;
- a revised contradiction check;
- a new rival-hypothesis prompt/procedure;
- a different way of building numeric distributions;
- a new evidence-deduplication heuristic;
- a new human-review trigger.

These usually belong in Skills, Profiles, heuristics, or tests.

## 11.3 Parametric change

A parametric change modifies configuration without changing structure or procedure.

Examples:

- model/provider;
- threshold;
- search budget;
- ensemble count;
- temperature;
- token limit;
- timeout;
- cost ceiling;
- model ordering.

Parametric changes should be easy to version and compare. They do not justify rewriting the Method.

This distinction protects Sherlock from architecture churn: not every performance tweak is a methodological discovery.

---

# 12. Relationship to Schemas, Skills, Runtime, Profiles, Evals

## Method ≠ Skill

The Method says **what epistemic work must happen and in what relationship**.

Skills define reusable procedures for **how to perform that work**.

The current seven-Skill trunk maps plausibly to this Method:

| Method responsibility | Primary Skill home |
|---|---|
| Stage 1 Resolution Interpretation | Resolution Audit |
| Stage 2 Typing / Routing | Question Diagnosis / Decomposition |
| Stage 3 Prior / Base Rate | Base Rate / Reference Class |
| Transversal evidence acquisition | Evidence Research |
| Stage 4 Causal Model + Stage 5 Rivals | Causal Model / Rival Hypotheses |
| Stage 6 Probability + Stage 7 QA | Probability Synthesis / QA |
| Stage 8 triggers + Reforecast/Postmortem | Reforecast / Learning |

The Method does not require one Skill per stage, and one Skill may serve more than one stage.

## Method ≠ Schema

The Method creates conceptual outputs. Schemas define their machine-readable representation.

Compatibility with the current Room 2 object language is strong:

| Method output/state | Existing Room 2 object |
|---|---|
| raw task | `Question` |
| interpreted target | `ResolutionContract` |
| one execution | `ForecastRun` |
| outside view | `ReferenceClass` |
| prior | `BaseRate` |
| information state | `EvidenceCard` |
| rival/scenario proposition | `Hypothesis` |
| mechanism/pathways | `CausalModel` |
| material belief movement | `ProbabilityUpdate` |
| scoreable final estimate | `ForecastOutput` |
| human override/review | `HumanIntervention` |
| detected failure | `FailureRecord` |
| resolved-case analysis | `Postmortem` |

This draft intentionally avoids creating new canonical objects for `Scenario`, `Signpost`, `RoutingPlan`, `Reconciliation`, or `Reforecast`.

## Method ≠ Runtime

Runtime decides how the process executes:

- orchestration;
- model calls;
- retries;
- parallelism;
- tool invocation;
- scheduling;
- cost control;
- persistence;
- submission;
- failure recovery.

The Method should survive a complete replacement of those components.

## Method ≠ Information Engine

The Method identifies information needs. The Information Engine satisfies them.

This distinction prevents the research stack from dictating forecasting epistemology.

## Method ≠ Profiles

Profiles specialize the trunk without redefining it. They may supply domain-specific heuristics, source families, reference-class libraries, and routing policies.

## Method ≠ Evals

The Method hands completed and resolved ForecastRuns into evaluation and learning. Evals decides:

- proper scoring implementation;
- calibration analysis;
- benchmark selection;
- judges;
- dashboards;
- ablations;
- experimental comparisons;
- leakage controls;
- promotion evidence.

The Method requires evaluability, not a specific evaluation framework.

---

# 13. Open Questions / Deferred Decisions

The following issues remain deliberately unresolved in `v0.1`:

1. **Depth-policy thresholds.** What signals justify moving from standard to deep analysis?
2. **Community reveal timing.** Should independent priors always be formed before crowd/market exposure, and what exceptions are valid?
3. **Reference-class weighting.** How should multiple plausible classes be combined or discounted?
4. **Minimum causal representation.** What is the smallest formal structure that remains useful across simple and complex questions?
5. **Meaningful-alternative threshold.** Which questions are too trivial/mechanical to justify a distinct rival hypothesis?
6. **Numeric distribution representation.** Quantiles, CDFs, parametric mixtures, spline methods, or other forms remain open.
7. **Aggregation policy.** Mean, median, logit, weighted aggregation, stacking, or adjudication remain experimental.
8. **Calibration policy.** When should Platt scaling, clipping, extremization, or other post-processing be applied?
9. **Human-review allocation.** Which stages/questions benefit enough to justify human intervention?
10. **Reforecast trigger thresholds.** What constitutes material new information versus noise?
11. **Domain-profile boundaries.** Which profiles are sufficiently different to deserve dedicated knowledge/routing?
12. **Specialized model use.** When do fine-tuned or domain-specific models add genuine non-redundant edge?
13. **Cost-aware EIV.** How should expected information value be approximated cheaply enough for routing?
14. **Decision value vs forecasting score.** When Sherlock moves beyond tournament forecasting, how should decision consequences influence depth without distorting probability truthfulness?

These are not omissions to hide. They are explicit experiment and red-team targets.

---

# 14. Method Summary Diagram

```text
                         ┌──────────────────────────────┐
                         │     INFORMATION ENGINE       │
                         │ past + present + monitoring  │
                         │ provenance / independence /  │
                         │ relevance / contradiction    │
                         └──────────────┬───────────────┘
                                        │ transversal
                                        ▼
┌──────────────────────────────────────────────────────────────────────┐
│ 1. QUESTION + RESOLUTION INTERPRETATION                              │
│    What exactly is being forecast?                                  │
└──────────────────────────────┬───────────────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────────────┐
│ 2. QUESTION TYPING + ROUTING                                        │
│    Format Adapter + Domain Profile + Depth Policy                    │
└──────────────────────────────┬───────────────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────────────┐
│ 3. PRIOR / BASE RATE / OUTSIDE VIEW                                 │
│    What should we expect before the current story?                   │
└──────────────────────────────┬───────────────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────────────┐
│ 4. CAUSAL MODEL                                                      │
│    How could the outcome occur? What are bottlenecks/pathways?       │
└──────────────────────────────┬───────────────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────────────┐
│ 5. SCENARIO CONTRAST + RIVAL HYPOTHESES                             │
│    What meaningful alternative could make the central model wrong?   │
└──────────────────────────────┬───────────────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────────────┐
│ 6. PROBABILITY SYNTHESIS                                             │
│    prior + evidence + model + alternatives + uncertainty             │
│                         → probability/distribution                    │
└──────────────────────────────┬───────────────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────────────┐
│ 7. QA + CONDITIONAL RECONCILIATION                                   │
│    valid output? scoreable? complete? conflicts to reconcile?         │
└──────────────────────────────┬───────────────────────────────────────┘
                               ▼
┌──────────────────────────────────────────────────────────────────────┐
│ 8. FORECAST + UPDATE TRIGGERS                                        │
│    final forecast + assumptions + signposts + falsifiers + gaps       │
└──────────────────────────────┬───────────────────────────────────────┘
                               │
                ┌──────────────┴──────────────┐
                ▼                             ▼
        REFORECASTING LOOP              RESOLUTION
        trigger → new info              outcome → score
        → material or noise?            → postmortem
        → linked ForecastRun            → case memory
        → explain delta                 → candidate lesson
                │                             │
                └──────────────┬──────────────┘
                               ▼
                       LEARNING / EXPERIMENTS
                test → retain / modify / reject

OBSERVABILITY spans the entire chain and preserves reconstructable state.
```

A compact version is:

```text
QUESTION
→ RESOLUTION
→ ROUTING
→ PRIOR
→ CAUSAL MODEL
→ RIVAL / SCENARIO CONTRAST
→ PROBABILITY
→ QA / CONDITIONAL RECONCILIATION
→ FORECAST + TRIGGERS
↺ REFORECAST
→ RESOLUTION / POSTMORTEM
→ LEARNING
```

---

# 15. Final Method Statement

Sherlock's Method is a stable epistemic trunk with conditional specialization.

It begins by defining the target, diagnoses what kind of problem it is, constructs an outside-view prior when defensible, builds the minimum causal model necessary to understand the event, preserves a meaningful alternative, translates prior plus information plus causal structure into a probability or distribution, applies mandatory QA and reconciles incompatible facts/models when such conflicts exist before aggregation, and finalizes a forecast together with the triggers that would cause it to be reconsidered.

Research and observability operate across the whole process rather than as isolated endpoints. Reforecasting preserves lineage. Resolution turns the forecast into a case. Learning then decides whether that case should remain memory, become an experiment, or eventually alter procedure.

The Method is intentionally silent about the technologies used to perform these functions.

That silence is a feature: **Sherlock's forecasting method should remain recognizable even when every model, provider, tool, and software implementation underneath it has changed.**

---

## REMAINING RED-TEAM / DEFERRED FLAGS

1. **Depth Policy remains empirical:** the Method now permits adaptive escalation, but exact escalation thresholds belong downstream.
2. **Minimum explanatory representation remains domain-sensitive:** statistical and causal structures are both allowed; Skills/Profiles must make this distinction operational without creating parallel Methods.
3. **Numeric forecasting remains adapter-heavy:** practical distribution construction still needs a dedicated downstream contract and regression suite.
4. **Community/market reveal timing remains unresolved:** the Method does not constitutionalize a universal crowd-reveal policy.
5. **Reforecast materiality remains empirical:** trigger types are defined, but thresholds for signal vs noise belong to Profiles/Runtime/Evals.
6. **Human intervention remains intentionally open:** the Method supports observable interventions but does not prejudge where humans add marginal value.
7. **Conditional modules need runtime discipline:** ensemble, critic, calibration, code, and deep research must not quietly become always-on defaults.
8. **Full literature compatibility should be rechecked when the canonical literature architecture report is available.**

---

# Appendix A — Non-Normative Evidence Tensions

This Method deliberately does not falsely resolve several live tensions in the Sherlock evidence base.

### Scaffolding

Scaffolding can materially improve forecasting, but additional structure can also degrade performance. Therefore the Method requires a stable trunk and permits scaffolding as conditional/procedural complexity rather than embedding a maximal scaffold into the core.

### Ensembling

Multiple forecasts often reduce variance and may add perspective, but redundant agents can reproduce the same error. Therefore the Method supports reconciliation/aggregation without requiring an ensemble or fixed member count.

### Calibration adjustment

Statistical recalibration can improve some systems, but may harm stronger or shifted systems. Therefore calibration belongs in conditional QA/experimentation, not the structural Method.

### Research breadth

Broader research may help, but provider count and URL count do not measure information independence. Therefore the Method requires information-gap-driven acquisition and provenance rather than a minimum provider count.

### Frontier models

Foundation-model quality matters, but model choice does not determine system quality. Therefore model selection is a parametric/runtime choice constrained by evaluation, not a Method stage.

### Fine-tuning

Forecast-specialized training may improve accuracy and decorrelation, but current evidence does not justify making fine-tuning a default Sherlock commitment. It remains experimental.

### Backtesting

Backtesting is valuable for iteration but vulnerable to temporal leakage and model pretraining contamination. The Method requires evaluability and traceable information cutoffs; Evals determines the testing protocol.

---


# Appendix B — Non-Normative Consistency Check Against Room 2 and Room 3

This draft was checked conceptually against the available Room 2 and Room 3 drafts.

## 15.1 Does every major Method output have a plausible data representation?

**Yes, with one caveat.** The current canonical object set can represent all eight stages without adding a new top-level object. Routing, signposts, reconciliation metadata, and scenarios can initially live inside `ForecastRun`, `Hypothesis`, `CausalModel`, and `ForecastOutput` structures. Red-team review should verify that this does not make those objects too overloaded.

## 15.2 Does every major Method operation have a plausible Skill home?

**Yes.** The seven-Skill architecture maps cleanly onto the Method. Evidence Research remains transversal, which is compatible with the Method's Information Engine treatment.

## 15.3 Did this draft accidentally create a new object or Skill?

**No.** It explicitly avoids creating `Scenario`, `Signpost`, `RoutingPlan`, `Reconciliation`, or `Reforecast` as new canonical objects and does not add a Skill.

## 15.4 Did it introduce implementation details downstream?

The draft intentionally avoids specific providers, APIs, model families, thresholds, prompt wording, databases, ensemble counts, and calibration transforms. Some examples are named only to clarify category boundaries, not as implementation commitments.

## 15.5 Did it contradict the available Mission or Constitution?

No material contradiction was identified against the available v0.1 Mission/Philosophy and Constitution. The exact revised versions named in the task were not available and therefore require a later compatibility check.

## 15.6 Did it create unnecessary stages because older documents had them?

No. The previous longer chain was consolidated into eight macro stages. Research/Information and Observability are transversal rather than serial stages; drivers/inhibitors/decomposition are absorbed into Causal Model; signposts/falsifiers are generated from scenario/rival reasoning and finalized as update triggers.

---


---

## 16. Integration clarification — Rooms 4A and execution profiles (2026-11-30)

**Scope:** This is an interface clarification, not a ninth epistemic stage and not a change to the eight-stage Method.

### 16.1 Research handoff (R1-A)

A forecasting Skill that identifies a consequential information gap passes a typed **information need** to Room 4A. Room 4A converts that need into an operational `ResearchRequest` with Question identity, requesting Skill, decision dependency, source-family preferences, information cutoff, and stop/escalation criteria. Room 4B retrieves; 4C processes sources and verifies provenance, common origin and temporal fit; 4D returns typed `EvidenceCard` artifacts and unresolved gaps to the requesting Skill/Runtime. The research loop is transversal and may recur when evidence or rival hypotheses reveal missing information.

The Research Engine **does not** manufacture probability updates. Outside-view prior, interpretation of evidence and translation into posterior probabilities remain responsibilities of the forecasting Skills and Runtime. An authoritative **resolution source** specifies how the event is adjudicated; an **information source** supplies observations; and a **historical reference source** supports a prior or a reference class. These may coincide but must not be conflated. See `docs/information_engine/RESEARCH_REQUEST_v0.1.md`.

### 16.2 Shared method, distinct execution profiles (R1-B)

FutureEval, Mantic, Human–AI and Finding-JSD simulation profiles use the **same eight epistemic stages**, not copies of Sherlock with divergent Constitutions. A profile selects platform formats, timing constraints, autonomy, research isolation, output rules, budget policy and relevant experiments; it **cannot override** the resolution contract, information cutoff, evidence provenance or numerical integrity.

- **FutureEval:** autonomous first-submission configuration; platform constraints determine whether updates are allowed.
- **Mantic:** configurable forecasting and independent/isolated multi-instance comparison where the experiment requires it.
- **Human–AI:** opt-in collaboration and review, with interventions recorded; not the default for all runs.
- **JSD simulation:** matched target/bins and explicit shared, isolated or hybrid research conditions; JSD measures dispersion, not truth or forecasting skill.

Implementation details and profile identifiers belong in Runtime/configuration and may be referenced from `ForecastRun`; the Method does not fix providers, agent counts, threshold values, or budgets.
