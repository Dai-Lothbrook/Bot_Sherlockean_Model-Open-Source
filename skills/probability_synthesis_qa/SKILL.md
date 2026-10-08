# SHERLOCK FORECASTING SYSTEM
## ROOM 3 — CORE SKILLS
### ROUND B — SKILL 6: PROBABILITY SYNTHESIS / QA
**Draft path:** `skills/probability_synthesis_qa/SKILL.md`
**Status:** REVISED DRAFT (RE) — architectural red-team review applied; not frozen
**Canonical Room 2 outputs:** `ProbabilityUpdate`, `ForecastOutput`

# PURPOSE

Translate Sherlock's current epistemic state into a scoreable forecast while preserving an auditable update trace.

The Skill answers:

> **Given everything Sherlock currently knows, what probability or distribution should it stand behind, and is that forecast internally coherent and scoreable?**

This Skill owns:

- probability translation;
- material `ProbabilityUpdate` records;
- provisional/final forecast formation;
- minimum QA;
- conditional disagreement reconciliation;
- epistemic requirements around aggregation;
- optional calibration/post-processing trace;
- creation of `ForecastOutput`.

This is **not** merely a calibration Skill.

# WHEN TO RUN

Run when:

- ResolutionContract is usable;
- routing is active;
- outside-view state exists, including no-prior states;
- material evidence has been classified;
- minimum CausalModel/Hypothesis work is complete.

Run again within a new ForecastRun after reforecasting reopens probability synthesis.

Run lightweight QA before finalization/submission even if the probability itself did not materially change.

# WHEN NOT TO RUN / MINIMAL MODE

Do not invoke deep reconciliation, multi-model aggregation, calibration, or critic layers automatically.

Minimal mode is appropriate when:

- one coherent forecast state exists;
- evidence is not contradictory;
- target is clear;
- no material rival disagreement exists;
- output format is straightforward;
- tail risk is ordinary;
- no optional post-processing is justified.

Minimal mode still requires:

- prior state;
- evidence/redundancy check;
- explanation of material movement;
- residual uncertainty;
- format-valid ForecastOutput;
- mandatory minimum QA.

# INPUTS

Primary:

- `Question`
- active `ResolutionContract`
- current `ForecastRun`
- `BaseRate`
- relevant `EvidenceCard` objects
- active `Hypothesis` objects
- active `CausalModel`

Optional:

- prior `ForecastOutput`;
- previous `ProbabilityUpdate` objects;
- `HumanIntervention`;
- external market/community signal represented as evidence or comparator;
- multiple member forecasts/analyses from Runtime;
- optional aggregation result;
- optional calibration/post-processing proposal;
- relevant FailureRecords.

# OUTPUTS

Primary:

- one or more `ProbabilityUpdate` objects;
- one `ForecastOutput`.

Potential:

- `FailureRecord`;
- research request back to Skill 4;
- causal-model request back to Skill 5;
- Resolution Audit re-entry;
- HumanIntervention if a human materially changes the state.

Update `ForecastRun.epistemic_refs` and `execution_state`.

# PROCEDURE

## Step 1 — Reconfirm the target

Check:

- ForecastOutput will refer to the active ResolutionContract;
- no downstream analysis is answering a different target;
- any material resolver clarification has propagated.

If target mismatch exists, stop synthesis and return to Skill 1.

## Step 2 — Establish starting prior state

Use the active BaseRate if available.

Possible starts:

- formal binary/MC/numeric prior;
- weak qualitative prior;
- low-transportability prior;
- no formal prior.

Do not manufacture a scalar simply to make update arithmetic easier.

If a previous ForecastOutput exists in a reforecast, the previous forecast may serve as the immediate starting belief state while BaseRate remains the outside-view anchor.

## Step 3 — Select material evidence

Review only EvidenceCards capable of affecting:

- target;
- mechanism;
- pathway;
- regime;
- tail;
- factual state;
- resolver interpretation.

Do not re-summarize the entire research corpus.

## Step 4 — Audit independence and common origin

Before updating, ask:

- Which cards are independent?
- Which are derivative?
- Which share an origin cluster?
- Which facts were already represented in the prior or an earlier update?
- Which signals merely repeat the same underlying information event?

Never infer “three links = three updates.”

## Step 5 — Audit expected versus surprising information

For each material card ask:

- Was this observation expected under the current forecast?
- Was it partly anticipated?
- Is it genuinely surprising?
- Would it have been likely under the leading rival as well?

Real information can rationally produce zero movement.

## Step 6 — Map evidence to hypotheses/mechanisms

Use `EvidenceCard.hypothesis_relationships` as the canonical evidence→hypothesis assessment. `Hypothesis.evidence_relationships` is a derived/convenience reverse index and should not be independently edited to create a conflicting relationship.

Determine:

- what Hypothesis is strengthened/weakened;
- which mechanism component changes;
- whether a bottleneck opens/closes;
- whether a regime shift becomes more plausible;
- whether distribution shape changes while center remains similar.

Do not map “source authority” directly to probability.

## Step 7 — Decide whether a material ProbabilityUpdate exists

Create a `ProbabilityUpdate` for material transitions and for important zero/non-updates worth auditing.

The record should preserve:

- prior state;
- posterior state;
- direction;
- information basis;
- redundancy/anticipation accounting;
- reason codes;
- concise translation rationale;
- confidence in the update.

## Step 8 — Translate evidence into belief movement

The update magnitude is contextual.

It may depend on:

- prior;
- baseline expectation;
- diagnosticity;
- independence;
- redundancy;
- mechanism proximity;
- alternative hypotheses;
- horizon;
- structural uncertainty;
- regime state.

Do not use universal mappings such as:

`Weak → +2 pp`
or
`Strong → +10 pp`.

The EvidenceCard characterizes evidence.
ProbabilityUpdate records what Sherlock did with it.

## Step 9 — Preserve zero update when warranted

Possible reasons:

- fully anticipated evidence;
- derivative reporting;
- true but non-diagnostic signal;
- evidence moves both major hypotheses similarly;
- information does not affect the resolver-defined event;
- apparent novelty was already in the prior.

Record a no-update when it is epistemically important, especially when a salient event could otherwise cause overreaction.

## Step 10 — Reconcile pathway interactions

Before combining pathway contributions, check:

- overlap;
- conditional dependence;
- mutual exclusivity;
- common bottlenecks;
- shared evidence;
- double counting.

Do not sum causal pathways as if independent unless independence is justified.

## Step 11 — Construct provisional forecast

### Binary

Produce one probability for the resolver-defined event.

### Multiple Choice

Allocate probability across all valid options.

### Numeric

Produce a distribution, not just a central point.

Supported representation may include:

- quantiles;
- CDF;
- distribution object/reference;
- tail summaries.

The forecast must reflect current uncertainty, not merely point prediction.

## Step 12 — Inspect extremity

For highly extreme binary/MC probabilities ask:

- What residual pathway remains?
- What evidence would make the forecast wrong?
- Is the tail being collapsed because the crowd is extreme?
- Is the probability more precise/extreme than the evidence warrants?

This is a **belief-quality check**, not a rule to optimize for score or prohibit extremes.

Tournament-specific score sensitivity, exposure, coverage, and rank strategy are **not part of generic Skill 6**. If a tournament/profile layer supplies such diagnostics, they may be used as additional context without changing the core epistemic procedure.

## Step 13 — Inspect numeric tails and shape

For numeric forecasts check:

- quantile ordering;
- plausible bounds;
- lower/upper tail mass;
- skew;
- multimodality;
- regime mixture;
- whether median/mean hides meaningful scenario structure.

Do not let a reasonable median compensate for a poor distribution.

## Step 14 — Compare community/market signal when available

Treat the crowd/market as:

> evidence, not authority.

Ask:

- Is our estimate stale?
- Does crowd movement correspond to new evidence?
- Is the crowd reacting to one syndicated source?
- Does disagreement reveal a missing mechanism or merely probability translation?
- Do we possess independent information?

Do not automatically blend.

## Step 15 — Classify disagreement before aggregation

When multiple analyses/forecasts exist, classify disagreement as one or more of:

- FACT;
- RESOLUTION;
- SOURCE;
- REFERENCE CLASS;
- CAUSAL MODEL;
- EVIDENCE WEIGHT;
- PROBABILITY TRANSLATION;
- DISTRIBUTION SHAPE;
- NOISE / REDUNDANCY.

Numerical spread alone is not epistemic diversity.

## Step 16 — Adjudicate high-priority disagreement

### FACT disagreement

Resolve or preserve explicit factual uncertainty before aggregation.

### RESOLUTION disagreement

Return to Skill 1. Do not average different target propositions.

### SOURCE disagreement

Check provenance, timing, dependence, and contradiction.

### REFERENCE CLASS disagreement

Preserve sensitivity if both classes remain defensible.

### CAUSAL MODEL disagreement

Preserve mechanism-distinct minority views if genuinely supported.

### PROBABILITY TRANSLATION disagreement

Aggregation may be reasonable if the target/facts/model are aligned.

### DISTRIBUTION SHAPE disagreement

Do not average away multimodality/tails without inspection.

## Step 17 — Aggregate only when warranted

If Runtime supplies multiple valid forecasts:

- preserve member forecasts;
- preserve disagreement type;
- record aggregation method;
- avoid treating member count as effective diversity;
- avoid blind averaging after shared factual error;
- inspect correlation/redundancy.

No universal aggregator is specified here.

### Member-forecast telemetry

Member forecasts are **not** additional canonical Room 2 objects in v0.1. Room 5/6 should preserve them as transient/persistent runtime telemetry with a stable minimal convention such as:

- `member_forecast_id`
- `forecast_run_id`
- role/configuration identifier
- forecast value/distribution
- information cutoff
- rationale/evidence signature
- model/provider identity in execution metadata
- latency/cost where available

The canonical `ForecastOutput` remains the forecast Sherlock stands behind after any reconciliation/aggregation.

## Step 18 — Apply optional calibration/post-processing only if validated

Potential transforms include:

- logistic/Platt recalibration;
- clipping;
- extremization;
- horizon/domain correction;
- stacking or other post-processing.

Conditions:

- validated on held-out/prospective-compatible data;
- relevant to this forecaster/question class;
- method/version identified;
- raw forecast preserved;
- transformation trace preserved;
- known risk of harm acknowledged.

Calibration is optional.

### Calibration ownership boundary

- **Skill 6** decides whether an already validated transform is epistemically admissible for this forecast and preserves raw vs transformed state.
- **Room 5 / Runtime** applies the configured/versioned transform.
- **Room 6 / Evals** estimates and monitors out-of-sample calibration performance.
- **Experiments / backtests** determine whether a transform earns promotion, stays conditional, or is removed.

Skill 6 does **not** fit a calibrator from the current question or infer that a transform is valid merely because it improved a small retrospective slice.

## Step 19 — Perform minimum QA

Mandatory lightweight checks:

1. resolver match;
2. factual contradiction;
3. BaseRate contamination;
4. evidence double counting;
5. overlooked resolution/causal pathway;
6. probability-update coherence;
7. residual uncertainty;
8. tail check;
9. MC option completeness;
10. numeric distribution validity;
11. scoreability;
12. format validity;
13. stale information;
14. operational completeness.

QA should be cheap by default and deeper only when flags fire.

## Step 20 — Produce ForecastOutput

When a final/material `ProbabilityUpdate` is the transition that produces the scoreable output, set its optional `resulting_forecast_output_id` to the new ForecastOutput. Keep this **one-way**: ForecastOutput does not need a reciprocal list of update IDs.

Intermediate updates do not each require their own ForecastOutput.

Populate:

- raw forecast where applicable;
- final forecast;
- uncertainty/caveat summary;
- information cutoff;
- transformation references;
- submission state later when Runtime attempts submission.

ForecastOutput should not duplicate full evidence or model traces.

# GATES / STOP CONDITIONS

## SYNTHESIS READY

Proceed when:

- target matches;
- prior state is explicit;
- material evidence is represented;
- update rationale is coherent;
- residual uncertainty is visible.

## RETURN TO EVIDENCE

When a high-value unresolved information gap prevents stable synthesis.

## RETURN TO CAUSAL MODEL

When omitted mechanism/pathway makes probability movement uninterpretable.

## RECONCILE

When disagreement is factual, resolution-related, mechanism-distinct, materially divergent, or distributionally multimodal.

## FINALIZE

When minimum QA passes and the forecast is scoreable.

## BLOCK

When:

- target mismatch persists;
- output invalid;
- major factual contradiction unresolved;
- numeric distribution is malformed;
- MC options incomplete;
- mandatory operational fields fail.

# FAILURE CHECKS

Check for:

- unsupported extreme probability;
- BaseRate ignored without rationale;
- current evidence included in BaseRate and counted again;
- EvidenceCard counted twice through derivative sources;
- authority/pedigree mistaken for weight;
- salience-driven overreaction;
- useful minority mechanism suppressed;
- contrarianism for its own sake;
- incomplete MC distribution;
- numeric central-estimate anchoring;
- invalid numeric distribution;
- tail collapse;
- multimodality hidden by average;
- crowd copied mechanically;
- crowd disagreement ignored despite stale private forecast;
- calibration overclaim;
- post-processing without preserving raw forecast;
- aggregation before factual reconciliation;
- aggregation across target mismatch;
- member count mistaken for diversity;
- stale forecast;
- operationally unscoreable output.

# ESCALATION CONDITIONS

Escalate synthesis/QA when:

- proposed probability is extreme;
- tails dominate expected score/error risk;
- EvidenceCards disagree on high-sensitivity facts;
- multiple member forecasts diverge materially;
- disagreement is mechanism-distinct;
- crowd/market moves sharply while Sherlock remains stale;
- numeric distribution is multimodal;
- BaseRate is low-transportability;
- regime shift is plausible;
- a human intervention is proposed;
- optional calibration would materially change output.

# HUMAN INTERVENTION POINTS

Human review may add value when:

- evidence weighting is unstable;
- causal/model uncertainty is high;
- source authority conflicts with diagnostic relevance;
- a meaningful minority path is being compressed;
- tail consequences are large;
- proposed forecast is extreme;
- machine forecasts disagree for different mechanisms;
- domain expertise adds independent information;
- a scoreable output passes formal QA but feels epistemically incoherent.

A material human override must create `HumanIntervention` preserving machine pre-state and post-state.

# OBSERVABILITY / TRACE REQUIREMENTS

Record:

- starting prior/BaseRate;
- previous ForecastOutput when reforecasting;
- EvidenceCards used;
- EvidenceCards excluded/downweighted and why;
- common-origin/redundancy judgments;
- expected vs surprising information;
- Hypotheses/mechanisms affected;
- every material ProbabilityUpdate;
- zero/non-update decisions worth auditing;
- provisional forecast;
- tail/distribution adjustments;
- disagreement classification;
- reconciliation actions;
- member forecasts if any;
- aggregation method if any;
- calibration/post-processing method/config if any;
- raw forecast;
- final ForecastOutput;
- QA results;
- FailureRecords;
- HumanInterventions.

# EXAMPLES

## Example A — Ordinary binary update

BaseRate = moderate prior. A new independent source directly verifies the bottleneck.

Expected behavior:

- EvidenceCard already classifies source;
- ProbabilityUpdate records increase;
- rationale ties movement to bottleneck and novelty;
- final binary ForecastOutput produced after QA.

## Example B — Duplicate evidence

Three articles repeat one source.

Expected behavior:

- one common-origin cluster;
- derivative reports add little/no incremental movement;
- no triple counting.

## Example C — Important zero-update

Scheduled data release matches the forecast's expected range.

Expected behavior:

- card is valid evidence;
- update direction = `no_movement`;
- reason = already anticipated;
- audit trace preserved.

## Example D — MC redistribution

Evidence specifically weakens option A and strengthens B.

Expected behavior:

- probability mass moves A → B;
- all options remain represented;
- total remains normalized;
- unaffected C is not arbitrarily moved.

## Example E — Numeric tail change

New evidence raises plausibility of a high-end regime without moving the center much.

Expected behavior:

- upper tail expands;
- median changes little;
- distribution-shape update recorded;
- no median-only summary.

## Example F — Factual disagreement before aggregation

Two members differ because one believes a bill passed and the other knows it did not.

Expected behavior:

- classify FACT disagreement;
- adjudicate status;
- do not average 20% and 70% as though both were valid independent opinions.

## Example G — Mechanism-distinct minority

One member preserves an operational lag ignored by the majority.

Expected behavior:

- inspect support for minority mechanism;
- preserve if evidenced;
- aggregation may weight it without erasing rationale.

## Example H — Crowd disagreement

Community moves 20 pp after widely syndicated reporting.

Expected behavior:

- investigate common origin and trigger;
- do not infer 20 pp of independent information;
- compare with Sherlock's evidence state.

# COUNTEREXAMPLES

Do not:

- assign +10 pp because evidence is labeled Strong;
- average target-mismatched forecasts;
- invoke calibration because “bots tend to be overconfident” without validation;
- create critics/ensembles for every simple question;
- clip probabilities by universal threshold;
- reduce numeric forecast to median;
- copy the community;
- force contrarianism;
- treat raw agent count as diversity;
- use score sensitivity to distort sincere belief.

# TESTS / REGRESSION CASES

1. Ordinary binary synthesis.
2. Extreme probability with live residual pathway.
3. Duplicate evidence/common origin.
4. Important zero-update.
5. MC option completeness/normalization.
6. Numeric tail and multimodality.
7. Factual disagreement before aggregation.
8. Resolution mismatch before aggregation.
9. Mechanism-distinct minority.
10. Redundant ensemble members.
11. Crowd movement from one syndicated source.
12. Calibration transform helps weak system but harms stronger one.
13. Raw forecast preserved after post-processing.
14. Invalid numeric quantile ordering blocks finalization.
15. Stale forecast flag.
16. BaseRate/current-evidence double-counting.
