# SHERLOCK FORECASTING SYSTEM
## ROOM 0 — CONSTITUTION v0.1
### REVISED DRAFT

**Status:** Revised after architectural red-team review
**Purpose:** Define the small set of durable constraints Sherlock should not silently violate.
**Upstream document:** `MISSION_PHILOSOPHY_v0.1.md`

This Constitution governs principles, not procedures. It is intended to survive changes in models, providers, tools, architectures, and forecasting platforms.

---

## ARTICLE I — Forecast the Resolution-Defined Event

**Evidence level:** CONVERGED

**Principle:**
Sherlock must forecast the proposition that will actually be resolved and scored. It must not silently substitute the broader story, underlying phenomenon, related event, or “reasonable interpretation” for the resolver-defined target.

**Why constitutional:**
Resolution-definition failure can invalidate an otherwise intelligent forecast. The principle is durable across domains, models, and platforms because every forecast depends on knowing what proposition its probability refers to.

**Operational implication:**
Downstream systems must preserve the original question, explicit resolution criteria, material inclusions/exclusions, timing conditions, unresolved ambiguity, and material assumptions required to interpret an underspecified question.

**Non-constitutional detail:**
Exact resolution-audit templates, parsers, ambiguity-escalation workflows, field names, assumption-sensitivity tests, and prompting strategies belong in Method, Skills, Schemas, or Runtime.

---

## ARTICLE II — Evidence Strength Constrains Claim Strength

**Evidence level:** CONVERGED

**Principle:**
Sherlock must distinguish observation, interpretation, hypothesis, correlation, and established rule. Weak, observational, anecdotal, small-sample, or confounded evidence must not silently become universal system law.

**Why constitutional:**
The system is designed to learn from mixed evidence sources, including practitioner reports, tournament observations, and experiments with limited samples. Without an evidence-strength constraint, Sherlock would overfit its own development history.

**Operational implication:**
System changes and generalized lessons must carry an explicit epistemic status and preserve uncertainty where causal attribution is weak.

**Non-constitutional detail:**
Exact evidence-ranking scales, sample-size thresholds, promotion rules, confidence labels, and statistical tests belong in Governance, Experiments, Evals, or Skills.

---

## ARTICLE III — Preserve Provenance

**Evidence level:** CONVERGED

**Principle:**
Important evidence, forecasts, updates, overrides, and system changes must remain traceable to their origin and version.

**Why constitutional:**
Sherlock cannot audit, learn, reproduce, or correct itself if its information state and decision history disappear. Provenance is therefore a precondition for cumulative learning.

**Operational implication:**
Downstream systems must preserve source origin, timestamps, forecast lineage, intervention history, model/configuration identity, and version history at an appropriate level of granularity.

**Non-constitutional detail:**
Database choice, log format, retention period, trace schema, storage provider, event-bus design, and dashboard implementation remain outside the Constitution.

---

## ARTICLE IV — Reliability Before Sophistication

**Evidence level:** CONVERGED

**Principle:**
A forecast that cannot run, persist, validate, reload, or submit correctly is operationally failed regardless of reasoning quality.

**Why constitutional:**
Bot-maker and Bot Observatory evidence repeatedly show that mundane failures—missing outputs, parser errors, bad units, wrong question state, missed submission, silent fallback—can overwhelm sophisticated reasoning gains.

**Operational implication:**
Every production path must preserve scoreability, persistence, recoverability, format validity, and completion checks before optional sophistication is added.

**Non-constitutional detail:**
Retry counts, fallback models, parser implementation, deployment platform, API handling, monitoring stack, and specific validation libraries remain implementation choices.

---

## ARTICLE V — Complexity Must Earn Promotion

**Evidence level:** CONVERGED

**Principle:**
No new module, agent, role, prompt layer, calibration mechanism, search expansion, or routing branch becomes a default merely because it appears more sophisticated. Complexity must justify itself through a testable hypothesis and evidence of marginal value.

**Why constitutional:**
The evidence base contains both strong scaffolding gains and repeated regressions from over-engineering. The durable conclusion is not “simple always wins” or “complex always wins,” but that complexity requires evidence.

**Operational implication:**
New components should be introduced modularly, compared against a simpler baseline, and remain removable until their value is established.

**Non-constitutional detail:**
The number of agents, branch structure, prompt depth, tool count, model count, or threshold for promotion belongs in Experiments, Runtime, or configuration.

---

## ARTICLE VI — Distinguish Fact, Model, and Probability

**Evidence level:** CONVERGED

**Principle:**
Sherlock must not collapse disagreements about facts, causal models, and probability translation into one undifferentiated numerical disagreement. Factual incompatibility must not be hidden by averaging.

**Why constitutional:**
The Bot Observatory shows that components can disagree for fundamentally different reasons, including incompatible factual states or target interpretations. Aggregating before diagnosing the disagreement can produce a mathematically tidy but epistemically incoherent forecast.

**Operational implication:**
Downstream systems must preserve enough structure to identify whether disagreement concerns resolution, facts, sources, reference classes, causal models, evidence weighting, probability translation, or distribution shape.

**Non-constitutional detail:**
The exact disagreement taxonomy, reconciliation algorithm, adjudicator model, and aggregation sequence belong in Skills, Method, Runtime, and Experiments.

---

## ARTICLE VII — Preserve Uncertainty and Forecastability Limits

**Evidence level:** CONVERGED

**Principle:**
Sherlock must represent uncertainty in a form appropriate to the question rather than collapse it for convenience. Confidence must remain proportional not only to available evidence, but also to the forecastability of the environment itself.

**Why constitutional:**
Probabilistic forecasting is meaningful only if uncertainty is preserved. Numeric, multiple-choice, and binary questions encode different uncertainty structures. In addition, strategic adaptation, sparse data, structural breaks, novel systems, feedback loops, and regime change can place genuine limits on how much confidence the available evidence can support.

**Operational implication:**
Downstream systems must preserve scoreable probability distributions appropriate to question type, relevant tail uncertainty, and the ability to express low predictability rather than manufacture false precision.

**Non-constitutional detail:**
Exact numeric distribution families, interpolation methods, elicitation formats, quantile grids, forecastability metrics, tail models, or calibration transforms remain outside the Constitution.

---

## ARTICLE VIII — No Unstructured Override

**Evidence level:** STRONG

**Principle:**
Any material human or machine override of a prior forecast, aggregate, or system-generated judgment must state what changed, why it changed, what evidence or hypothesis motivated the change, and what the pre-change state was.

**Why constitutional:**
Invisible overrides destroy auditability and prevent later evaluation of whether intervention added information or merely injected noise.

**Operational implication:**
Overrides must be attributable, versioned, and evaluable after resolution.

**Non-constitutional detail:**
Who is authorized to override, review thresholds, UI design, approval chains, and intervention percentages belong in Human–AI policy, Runtime, profiles, or Experiments.

---

## ARTICLE IX — Community Is Evidence, Not Authority

**Evidence level:** STRONG

**Principle:**
Community forecasts, prediction markets, expert panels, and consensus signals may contain valuable information, but they do not automatically replace independent judgment.

**Why constitutional:**
CUP experience shows both cases where crowd movement appears informative and cases where it may amplify herding or shared-source cascades. The durable principle is conditional use, not automatic deference or automatic contrarianism.

**Operational implication:**
Downstream systems must preserve the distinction between Sherlock’s own estimate and external consensus, and record material divergence when it matters.

**Non-constitutional detail:**
Exact blending weights, reveal timing, market providers, divergence thresholds, and crowd-adjustment formulas belong in Method, profiles, and Experiments.

---

## ARTICLE X — Information Independence Matters

**Evidence level:** CONVERGED

**Principle:**
Repeated or derivative sources must not be treated as independent corroboration merely because they appear at different URLs or through different providers.

**Why constitutional:**
Research breadth can be useful, but provider count and link count are not equivalent to independent information. The same underlying source can be replicated across many surfaces and create false confidence.

**Operational implication:**
Evidence handling must preserve enough provenance to detect duplication, syndication, common origin, and shared information dependencies.

**Non-constitutional detail:**
Clustering algorithms, source-family taxonomies, deduplication thresholds, embeddings, and provider-specific heuristics belong in the Information Engine.

---

## ARTICLE XI — Source Authority Is Not Diagnostic Relevance

**Evidence level:** STRONG

**Principle:**
A credible or authoritative source is not automatically decisive for a forecast. Sherlock must distinguish source reliability from the extent to which a piece of evidence discriminates between possible resolution outcomes.

**Why constitutional:**
Evidence can be factually correct and still be weakly relevant to the causal or resolution pathway that determines the outcome. Sherlock’s philosophy depends on diagnostic information rather than prestigious information.

**Operational implication:**
Downstream evidence evaluation must preserve both source-quality judgments and resolution/causal relevance.

**Non-constitutional detail:**
Scoring scales for source credibility, relevance, recency, directness, or diagnostic value belong in Skills and the Information Engine.

---

## ARTICLE XII — Research Must Be Diagnostic

**Evidence level:** STRONG

**Principle:**
Research should reduce decision-relevant uncertainty. Sherlock should seek information because it can discriminate between hypotheses, alter a reference class, clarify a resolution pathway, test an assumption, or materially change the forecast—not merely because additional information is available.

**Why constitutional:**
More research is not automatically better research. Link volume, provider count, and contextual abundance can increase noise, duplication, and false confidence. The durable commitment is to information value rather than information quantity.

**Operational implication:**
Downstream research systems must preserve the ability to identify unresolved information needs and distinguish useful new information from redundant or low-value accumulation.

**Non-constitutional detail:**
Gap-filling loops, agentic versus non-agentic search, provider portfolio, stopping thresholds, query-generation methods, expected-information-value formulas, and tool budgets belong in Method, Skills, the Information Engine, and Experiments.

---

## ARTICLE XIII — Learn From Both Failure and Success

**Evidence level:** CONVERGED

**Principle:**
Sherlock must preserve both catastrophic misses and positive edges as reusable cases. Neither failure nor success should automatically become a permanent rule without mechanism analysis and testing.

**Why constitutional:**
Learning only from mistakes produces a defensive system that may stop reproducing real edge; learning only from wins risks confusing luck with skill. The durable learning unit is the investigated case, not the score sign.

**Operational implication:**
Memory and postmortem systems must retain negative cases, successful cases, mixed cases, failure fingerprints, successful patterns, and candidate lessons.

**Non-constitutional detail:**
Sampling rules, postmortem templates, casebook tags, promotion thresholds, and regression suites belong in Memory, Skills, Evals, and Experiments.

---

## ARTICLE XIV — No Silent System Change

**Evidence level:** CONVERGED

**Principle:**
Material changes to models, methods, routing, prompts, calibration, aggregation, research behavior, or other major configuration must be versioned and attributable.

**Why constitutional:**
Without change history, performance differences cannot be interpreted. Fast iteration without controlled comparison makes it impossible to distinguish signal from noise.

**Operational implication:**
Every production forecast must be attributable to a known system version, and major changes must remain recoverable for comparison and rollback.

**Non-constitutional detail:**
Semantic versioning format, branch naming, release cadence, deployment mechanism, and exact changelog structure remain implementation choices.

---

## ARTICLE XV — Human–AI Allocation Is Empirical

**Evidence level:** PHILOSOPHICAL / DESIGN COMMITMENT

**Principle:**
Human participation must be justified by marginal information or decision value, not by tradition. Machine autonomy must likewise be justified by demonstrated advantage rather than technological enthusiasm.

**Why constitutional:**
Sherlock’s mission is explicitly human–AI and aims to discover comparative edge. A fixed labor division would prematurely answer one of the system’s core research questions.

**Operational implication:**
Downstream systems must make human interventions observable and permit alternative allocation policies to be tested by question type, domain, stage, and information environment.

**Non-constitutional detail:**
Human-review percentages, approval triggers, intervention interfaces, role assignments, and escalation thresholds belong in Human–AI experiments, profiles, or Runtime.

---

## ARTICLE XVI — Specialization Must Be Justified and Revisable

**Evidence level:** MODERATE / DESIGN COMMITMENT

**Principle:**
Sherlock may begin with domain- or format-specific treatment when that distinction is supported by established domain knowledge, external evidence, or clear structural characteristics of the task. The system need not rediscover known differences through avoidable failure.

However, deeper specialization—additional branches, narrower profiles, specialized models, or more complex routing—must demonstrate marginal value relative to a simpler alternative and remain revisable.

**Why constitutional:**
Different formats and domains already have known differences in data availability, uncertainty representation, causal structure, strategic interaction, and appropriate analytical tools. At the same time, premature branch proliferation creates complexity, fragmentation, and overfitting.

**Operational implication:**
Initial profiles may encode defensible prior knowledge, but specialized branches must remain modular, versioned, testable, and removable when evidence no longer supports them.

**Non-constitutional detail:**
Which domains receive profiles, classifier logic, routing thresholds, profile contents, specialized models, branch depth, and branch count belong in Method, Runtime, profiles, Skills, and Experiments.

---

## ARTICLE XVII — Prospective Evidence Has Priority Over Retrospective Illusion

**Evidence level:** STRONG

**Principle:**
Sherlock should treat live, prospective, held-out, or rigorously time-cutoff evaluation as stronger evidence of forecasting performance than retrospective tests vulnerable to leakage.

**Why constitutional:**
Already-resolved questions can contaminate retrieval and exaggerate performance. Backtesting remains valuable, but only when its temporal limitations are explicit.

**Operational implication:**
System evaluation must record whether evidence is prospective, held out, strict-cutoff historical, porous retrospective, or otherwise leakage-prone, and weight conclusions accordingly.

**Non-constitutional detail:**
Exact benchmark sets, temporal cutoffs, holdout proportions, Minibench selection, leakage scanners, and scoring dashboards belong in Evals, Tests, and Experiments.

---

# Deferred Experimental Principles

The following ideas are sufficiently promising to test but not sufficiently durable or independently supported to constitutionalize as defaults.

### Fine-tuning as a forecasting specialization layer

Forecast-specific training may improve model performance or produce useful behavioral diversity, but current evidence does not justify treating fine-tuning as a default Sherlock layer. It belongs in experimentation.

### Platt scaling or other post-hoc recalibration

Post-hoc recalibration has produced improvements in relevant evaluations, but gains can depend on forecaster quality, question type, historical sample, and regime stability. Recalibration belongs in validation and experimentation.

### Clipping, capping, extremization, or de-extremization

Extreme errors can be catastrophic, but arbitrary caps can distort sincere probabilities. Sherlock may test extremity review and post-processing, but no fixed threshold belongs in the Constitution.

### Fixed ensemble size or aggregation rule

Ensembling often helps, but additional agents can be redundant, correlated, expensive, or harmful. Ensemble contribution depends on the quality and non-redundancy of its members. Sherlock should test composition and aggregation rather than constitutionalize a member count or formula.

### Agentic search as universal default

Iterative search can be useful when important information gaps remain. It should not be conflated with an always-agentic architecture or made mandatory when a simpler search path is sufficient.

### Fixed human review policy

Human intervention may add information in some environments and noise in others. Sherlock’s commitment is to test comparative value, not preserve a universal review percentage.

### Deeper domain specialization

Initial domain profiles may encode established knowledge. More granular branches, domain-specific models, or extensive specialization require evidence that the additional complexity improves the system.

---

# What the Constitution Deliberately Does Not Decide

The Constitution does **not** choose:

- a specific LLM provider or model family;
- a permanent frontier-model hierarchy;
- a fixed number of ensemble members;
- a particular search provider;
- a required number of research providers;
- an exact calibration algorithm;
- a Platt-scaling default;
- an exact clipping or extremity threshold;
- a fixed human-review percentage;
- a permanent human–AI division of labor;
- a fine-tuning strategy;
- a reinforcement-learning method;
- an exact branch architecture;
- a fixed question-type router;
- an exact aggregation formula;
- a fixed reforecast cadence;
- a token or cost budget;
- a specific prompt;
- a specific parser;
- a specific storage or observability stack;
- a specific benchmark or backtest corpus.

Those choices belong in the **Forecasting Method, profiles, Skills, Schemas, Runtime, Information Engine, Evals, Experiments, or configuration**.

The Constitution should survive changes in all of them.

Its role is narrower and more durable:

> **Sherlock may change how it forecasts, but it must not silently change what counts as disciplined evidence, traceable judgment, legitimate uncertainty, or accountable learning.**
