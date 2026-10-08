# SHERLOCK FORECASTING SYSTEM
## ROOM 3 — CORE SKILLS
### ROUND B — SKILL 7: REFORECAST / LEARNING
**Draft path:** `skills/reforecast_learning/SKILL.md`
**Status:** REVISED DRAFT (RE) — architectural red-team review applied; not frozen
**Canonical Room 2 outputs:** new `ForecastRun`, updated epistemic objects as needed, `ForecastOutput`, `Postmortem`

# PURPOSE

Keep Sherlock current as the world changes and convert resolved forecasting experience into controlled learning.

The Skill answers two linked questions:

> **Has enough changed to justify a new forecast?**

and, after resolution:

> **What should Sherlock learn from how this case unfolded?**

The two functions share the same lineage requirement: Sherlock must be able to reconstruct what it knew, what changed, what it did, and what happened.

This Skill does **not** create a canonical Reforecast object.

Reforecasting is:

`ForecastRun(t0) → trigger → ForecastRun(t1)`

with preserved lineage.

# WHEN TO RUN

## Reforecast side

Run when:

- a monitored signpost fires;
- a falsifier fires;
- resolver clarification appears;
- new diagnostic evidence arrives;
- official data release arrives;
- structural/regime change is detected;
- contradiction is discovered;
- actor behavior materially changes;
- deadline approaches and hazard changes;
- forecast is stale enough to merit review;
- market/community movement is large enough to warrant investigation;
- scheduled review is due where appropriate.

## Learning side

Run after:

- the question resolves;
- authoritative outcome/resolver state is available;
- forecast lineage can be reconstructed.

Postmortem may be delayed briefly when resolution itself is contested, but not indefinitely.

# WHEN NOT TO RUN / MINIMAL MODE

Do not open a full reforecast for every article, mention, or duplicated signal.

Minimal monitoring mode:

- classify new information;
- test materiality;
- return `NO MATERIAL UPDATE` when appropriate.

Do not rerun every Method stage when only one state changed.

For learning, minimal Postmortem may be appropriate for ordinary low-impact cases, but every resolved production case should eventually be classifiable enough to support calibration/evaluation and memory.

# INPUTS

## Reforecast

- current `ForecastRun`;
- current `ForecastOutput`;
- parent-run lineage;
- signposts/falsifiers;
- new `EvidenceCard` objects;
- updated resolver information;
- updated ReferenceClass/BaseRate if genuinely changed;
- active/new Hypothesis and CausalModel state;
- FailureRecords;
- community/market movement where represented;
- staleness/monitoring metadata.

## Learning

- complete ForecastRun lineage;
- ForecastOutputs;
- ProbabilityUpdates;
- ResolutionContracts;
- ReferenceClasses/BaseRates;
- EvidenceCards;
- Hypotheses/CausalModels;
- HumanInterventions;
- FailureRecords;
- final resolution/outcome;
- scoring/eval data when available.

# OUTPUTS

## Reforecast

Primary:

- a **new `ForecastRun`** with `run_type = reforecast`;
- `parent_run_id`;
- trigger;
- changed stages;
- change reason;
- updated Room 2 objects only where needed;
- new `ForecastOutput` if forecast state is re-finalized.

Potential:

- new ProbabilityUpdate;
- revised ResolutionContract;
- new/revised EvidenceCards;
- revised Hypothesis/CausalModel;
- HumanIntervention;
- FailureRecord.

## Learning

Primary:

- `Postmortem`.

Potential:

- candidate lesson;
- regression-test link;
- experiment link;
- Skill/profile/routing/Information Engine/Runtime/Method candidate;
- FailureRecord discovered retrospectively.

Do not automatically edit Skills from a Postmortem.

# PROCEDURE

# PART A — REFORECAST

## Step 1 — Detect trigger

Trigger types may include:

- new diagnostic evidence;
- resolver clarification;
- signpost reached;
- falsifier reached;
- official release;
- contradiction discovered;
- actor behavior change;
- structural break;
- regime change;
- approaching deadline;
- staleness;
- community/market movement;
- scheduled review.

Record the trigger before doing a full rerun.

### Transient monitoring-request interface

Hypothesis stores signposts/falsifiers canonically; Room 5/Information Engine needs an execution interface to monitor selected ones.

When promoting a signpost to active monitoring, use a transient request carrying at least:

- `monitor_request_id`
- `question_id`
- `source_hypothesis_id`
- signpost/falsifier description
- trigger condition
- valid-until / relevant horizon where known
- desired source family or observable
- priority
- requested-by Skill

Room 5 chooses polling cadence, tools, model/provider, retries, and persistence. This request is **not** a new Room 2 canonical object.

## Step 2 — Apply materiality test

Ask:

1. Is the information genuinely new?
2. Is it independent?
3. Is it diagnostic?
4. Was it already anticipated?
5. Does it affect:
   - resolver interpretation;
   - BaseRate/reference class;
   - factual world state;
   - mechanism;
   - pathway;
   - Hypothesis plausibility;
   - distribution tail;
   - regime;
   - uncertainty?
6. Could it plausibly change the scoreable forecast materially?
7. Has uncertainty changed even if central probability has not?

Possible result:

`NO MATERIAL UPDATE`

A no-update is not a failure.

Routine monitoring noise may remain in Room 6 monitoring trace without creating a new ForecastRun. If Sherlock performs a deliberate forecast review and an important zero-update is itself part of the epistemic record, Runtime may open a light reforecast run and record the zero `ProbabilityUpdate`; do not create runs for every article or duplicate signal.

## Step 3 — Detect duplicate/noise trigger

If the trigger is:

- derivative news;
- source repetition;
- superficial community movement;
- expected scheduled release;
- irrelevant salience;

then:

- update evidence state if needed;
- record no material change;
- do not create unnecessary deep reruns.

## Step 4 — Create a new ForecastRun when reforecasting is warranted

Do not overwrite t0.

Create t1 with:

- new `forecast_run_id`;
- same `question_id`;
- active `resolution_contract_id`;
- `run_type = reforecast`;
- `parent_run_id = t0`;
- previous ForecastOutput reference;
- trigger;
- changed stages;
- change reason;
- updated information cutoff.

## Step 5 — Reopen only affected stages

Examples:

### Resolver clarification

Reopen:

- Resolution Audit;
- all downstream states whose target changed.

### New current evidence

Usually reopen:

- Information Strategy / Evidence;
- Probability Synthesis;
- CausalModel only if mechanism interpretation changed.

### New macro data

Reopen:

- evidence;
- statistical/generative model if regime/parameter state changes;
- synthesis.

Do not rerun unrelated resolution/outside-view work by default.

### Structural/regime break

Reopen:

- ReferenceClass/BaseRate **transportability** where necessary;
- CausalModel/Rivals;
- Probability Synthesis.

### BaseRate preservation rule

Do **not** automatically rebuild the BaseRate from current-case evidence during reforecast.

Current-case news/status belongs in EvidenceCard → ProbabilityUpdate.

Revise/supersede the BaseRate only when the outside-view object itself materially changes, for example:

- newly available historical/base-rate data;
- changed reference-class definition;
- changed horizon/exposure basis;
- structural/regime change that alters transportability;
- correction to the original outside-view construction.

When BaseRate changes, preserve the prior version and record why the change is an outside-view revision rather than inside-view updating.

### Duplicate news

May require only:

- Evidence triage;
- no new ForecastRun if forecast state need not be re-finalized.

## Step 6 — Handle staleness

Staleness is a review trigger, not an automatic update.

Ask:

- Has relevant world state changed?
- Are prior assumptions still valid?
- Has the information environment evolved?
- Has time-to-deadline changed hazard?
- Has the crowd moved for a real informational reason?
- Is the forecast still aligned with current evidence cutoff?

Possible result:

- review completed, no change;
- light reforecast;
- deep reforecast.

## Step 7 — Update affected Room 2 objects

Version only what changed.

Examples:

- revised ResolutionContract after clarification;
- new EvidenceCards;
- new/changed Hypothesis;
- revised CausalModel;
- new ProbabilityUpdate;
- new ForecastOutput.

Do not duplicate unchanged objects merely for cosmetic completeness unless the storage/versioning convention explicitly requires snapshots.

## Step 8 — Record why probability changed

A new ForecastOutput must remain attributable to:

- changed evidence;
- changed model;
- changed resolver interpretation;
- changed prior;
- changed tail/regime;
- human intervention;
- optional post-processing change.

“New run” alone is not an explanation.

# GATES / STOP CONDITIONS — REFORECAST

## NO MATERIAL UPDATE

Use when trigger information is:

- redundant;
- expected;
- non-diagnostic;
- already represented;
- too weak to affect current uncertainty.

## LIGHT REFORECAST

Use when:

- evidence state changed;
- causal structure is stable;
- only probability synthesis must be reopened.

## DEEP REFORECAST

Use when:

- target changed;
- structural break occurred;
- CausalModel materially changed;
- BaseRate transportability changed;
- strategic regime shifted;
- high-value contradiction is unresolved.

## BLOCK

Use when new resolver ambiguity or factual contradiction makes a scoreable update unsafe.

# PART B — POST-RESOLUTION LEARNING

## Step 9 — Freeze the resolution record

Record:

- outcome;
- resolver/source;
- resolution timestamp;
- final relevant ResolutionContract.

Do not start learning from an unverified outcome.

## Step 10 — Reconstruct the ex-ante information state

Use stored traces to separate:

### Knowable at forecast time

Information actually available before the relevant cutoff.

### Hindsight-only information

Facts that became visible only after the forecast.

### Missed-but-available information

Information Sherlock could reasonably have found but did not.

### Unexpected event

Information or event not reasonably foreseeable from the ex-ante state.

This split is mandatory for outcome-bias protection.

## Step 11 — Reconstruct forecast history

Summarize/reference:

- initial ForecastOutput;
- important reforecasts;
- major ProbabilityUpdates;
- zero/non-updates;
- HumanInterventions;
- FailureRecords;
- final ForecastOutput;
- score/eval state.

Do not copy the entire run trace into Postmortem.

## Step 12 — Score where appropriate

Record available measures such as:

- Brier;
- log score;
- CRPS;
- platform-specific score;
- peer score;
- coverage/rank context.

Score is evidence about forecast performance, not an automatic verdict on process.

## Step 13 — Classify process

Use Room 2 states:

- `correct_good_process`
- `correct_partly_luck`
- `wrong_identifiable_process_failure`
- `wrong_defensible_process`
- `low_predictability_noisy_case`
- `operational_failure`
- `mixed_uncertain_attribution`

Do not derive these mechanically from score.

## Step 14 — Apply outcome-bias guard

Never infer:

- event occurred → high probability was correct;
- event did not occur → low probability was correct;
- positive score → method was good;
- negative score → method was bad.

One outcome is not a calibration study.

Evaluate the forecast using information reasonably available at the time.

## Step 15 — Analyze failures

Link existing FailureRecords.

Create a retrospective FailureRecord only when a process/operational problem can be articulated independently of outcome.

Possible classes include:

- resolution failure;
- factual contradiction;
- forced reference class;
- evidence dependence/double counting;
- causal monoculture;
- evidence-weighting error;
- distribution/tail failure;
- stale forecast;
- update failure;
- operational failure;
- calibration overclaim;
- architecture attribution error.

## Step 16 — Analyze successes symmetrically

Ask:

- Did the Resolution Audit prevent a target error?
- Did a ReferenceClass provide a useful anchor?
- Did a minority Hypothesis preserve a real pathway?
- Did independent evidence improve judgment?
- Did a correct zero-update prevent overreaction?
- Did tail reasoning protect the forecast?
- Did timely reforecasting matter?
- Did a human intervention add independent information?
- Did operational reliability preserve coverage?
- Is the apparent success repeatable or likely luck?

Do not let postmortems become a failure-only library.

## Step 17 — Assess forecastability

Classify how predictable the case was ex ante.

Consider:

- signal availability;
- hidden/private information;
- structural break;
- stochastic shock;
- adversarial behavior;
- measurement noise;
- event rarity.

A wrong forecast in a low-predictability environment may be defensible.

## Step 18 — Generate candidate lessons

Each lesson should state:

- candidate lesson;
- evidence strength;
- destination;
- promotion status;
- recurrence evidence needed;
- supporting refs.

Potential destinations:

- memory;
- Skill;
- profile;
- routing;
- Information Engine;
- Runtime;
- test;
- experiment;
- Method candidate.

## Step 19 — Apply memory → procedure discipline

Required chain:

`CASE`
→ `CANDIDATE LESSON`
→ `TEST / RECURRENCE`
→ `EVIDENCE`
→ `POSSIBLE PROCEDURAL CHANGE`

Forbidden chain:

`CASE`
→ `AUTOMATIC NEW RULE`

Single cases normally remain:

- memory only;
- candidate;
- test required.

## Step 20 — Distinguish change type

If evidence later supports system modification:

### Parametric

Examples:

- threshold;
- budget;
- trigger sensitivity;
- model/weight/config.

Lowest redesign burden.

### Procedural

Examples:

- Skill gate;
- check;
- escalation condition;
- evidence-handling procedure.

Requires broader validation.

### Structural

Examples:

- new canonical object;
- new module;
- change to Method anatomy;
- new architecture relationship.

Requires strongest evidence because it propagates across Rooms.

## Step 21 — Create regression/experiment hooks

Translate high-value lessons into:

- regression tests;
- adversarial cases;
- prospective experiments;
- human-AI allocation tests;
- ablations.

A postmortem is useful when it changes what Sherlock knows how to test, not merely when it tells a compelling story.

# GATES / STOP CONDITIONS — LEARNING

## POSTMORTEM READY

Proceed when:

- resolution is verified;
- run lineage is reconstructable;
- ex-ante/hindsight split is possible;
- process classification is supported;
- success/failure analysis is explicit.

## HOLD

Delay final classification when:

- resolver outcome is contested;
- key logs are missing;
- score computation is incomplete;
- attribution is too uncertain.

Use `mixed_uncertain_attribution` when uncertainty is real rather than forcing a story.

## LESSON MEMORY ONLY

Use for salient one-off findings with no recurrence evidence.

## TEST REQUIRED

Use when a candidate lesson is plausible and testable but not established.

## SUPPORTED / PROMOTED

Reserve for repeated/prospective evidence sufficient for the relevant destination.

Promotion itself should occur through governance/change control, not automatically inside this Skill.

# FAILURE CHECKS

## Reforecast failures

Check for:

- reacting to noise;
- failing to update after meaningful evidence;
- treating every article as trigger;
- rerunning whole pipeline unnecessarily;
- stale forecast;
- repeated evidence counted as new;
- parent lineage missing;
- probability change without recorded reason;
- resolver clarification not propagated;
- structural break not reopening outside view/model;
- crowd movement copied mechanically.

## Learning failures

Check for:

- hindsight bias;
- outcome bias;
- postmortem storytelling;
- score used as sole process verdict;
- one case promoted directly into Skill;
- lucky success labeled good process;
- defensible miss labeled failure only because event resolved against it;
- successes ignored;
- operational failure ignored because reasoning was good;
- human intervention assumed beneficial because human made it;
- FailureRecord duplicated instead of referenced;
- structural change proposed from anecdote.

# ESCALATION CONDITIONS

Escalate reforecasting when:

- resolver changes;
- regime/structural break occurs;
- key falsifier fires;
- multiple high-impact assumptions fail;
- current CausalModel no longer explains evidence;
- BaseRate transportability collapses;
- tail regime changes materially.

Escalate learning depth when:

- case caused catastrophic score loss;
- case produced unusually strong positive edge;
- human intervention was material;
- rare failure fingerprint appeared;
- model/crowd disagreement was extreme;
- operational failure affected coverage;
- result challenges an existing Skill rule;
- case may justify structural change.

# HUMAN INTERVENTION POINTS

## During reforecast

Human review may add value when:

- trigger materiality is ambiguous;
- strategic interpretation changed;
- resolver clarification is subtle;
- model wants to reopen many stages unnecessarily;
- an extreme forecast persists after new contrary evidence;
- a human has independent current information.

## During learning

Human review may add value when:

- process vs luck attribution is ambiguous;
- postmortem risks hindsight narrative;
- lesson promotion is proposed;
- a high-salience case could distort system learning;
- HumanIntervention itself is being evaluated.

Human judgments must remain attributable and evaluable.

# OBSERVABILITY / TRACE REQUIREMENTS

## Reforecast

Record:

- trigger type;
- trigger description;
- parent ForecastRun;
- previous ForecastOutput;
- materiality decision;
- evidence novelty/independence/diagnosticity;
- affected stages;
- unchanged stages;
- revised object IDs/versions;
- new ProbabilityUpdates;
- probability/distribution delta;
- reason for delta;
- `NO MATERIAL UPDATE` when relevant;
- staleness review outcome;
- human intervention;
- FailureRecord.

## Learning

Record:

- resolution;
- resolver/source;
- run lineage;
- initial/final forecasts;
- important reforecasts;
- scores/evals;
- ex-ante knowable information;
- hindsight-only information;
- missed-but-available information;
- unexpected events;
- process classification;
- forecastability;
- failures;
- successes;
- surprises/residual uncertainty;
- candidate lessons;
- evidence strength;
- promotion status;
- test/experiment links;
- proposed change type.

# EXAMPLES

## Example A — Material new evidence

Independent primary evidence directly opens the central bottleneck.

Expected behavior:

- materiality = yes;
- create t1 with parent t0;
- reopen Evidence + Synthesis;
- CausalModel only if pathway structure changes;
- record ProbabilityUpdate and new ForecastOutput.

## Example B — Duplicate news

Five outlets repeat one wire report already represented.

Expected behavior:

- no material new information;
- possibly update provenance/dedup state;
- `NO MATERIAL UPDATE`;
- no unnecessary full reforecast.

## Example C — Resolver clarification

Platform clarifies what qualifies.

Expected behavior:

- new ResolutionContract version;
- create new ForecastRun;
- identify downstream objects tied to old target;
- rerun affected stages.

## Example D — Structural break

A regime-changing event makes historical class poorly transportable.

Expected behavior:

- reopen BaseRate transportability;
- reopen CausalModel;
- new ProbabilityUpdates;
- preserve old run.

## Example E — Stale review with no change

Forecast has not been touched in days, but the world state and assumptions remain stable.

Expected behavior:

- review staleness;
- no probability movement;
- trace review result;
- do not change probability for activity's sake.

## Example F — Strong-process success

Forecast wins and process trace shows:

- correct target;
- sound outside view;
- diagnostic evidence;
- justified updates;
- plausible tail.

Expected behavior:

- success analysis;
- preserve positive case;
- candidate lesson may remain memory pending recurrence.

## Example G — Lucky success

Forecast wins but decisive outcome was caused by hidden information and Sherlock's stated mechanism was wrong.

Expected behavior:

- `correct_partly_luck`;
- do not promote causal story;
- perhaps preserve calibration restraint if independently defensible.

## Example H — Wrong but defensible

Tail event occurs despite sound process and nonzero tail mass.

Expected behavior:

- `wrong_defensible_process`;
- do not manufacture FailureRecord solely from outcome;
- examine whether tail probability was reasonable ex ante.

## Example I — Operational failure

Forecast was generated but never submitted.

Expected behavior:

- `operational_failure`;
- reference submission FailureRecord;
- generate regression-test candidate;
- separate reasoning quality from execution failure.

# COUNTEREXAMPLES

Do not:

- update because “something happened” without materiality;
- overwrite ForecastRun t0;
- rerun Resolution Audit because an unrelated data point changed;
- change BaseRate because current news is bullish;
- turn every resolved case into a new Skill rule;
- judge process from outcome sign alone;
- learn only from failures;
- assume human override helped because final score improved once;
- propose a new canonical schema after one unusual case.

# TESTS / REGRESSION CASES

1. Material evidence → new parent-linked ForecastRun.
2. Duplicate article → no material update.
3. Resolver clarification → new ResolutionContract + reopened downstream stages.
4. Structural break → outside-view/model reopened.
5. Stale forecast review → no-change allowed.
6. Expected official release → no update.
7. Strong-process success.
8. Lucky success.
9. Wrong but defensible process.
10. Clear process failure.
11. Operational submission failure.
12. Human intervention helps once → no automatic policy.
13. Candidate lesson requires recurrence.
14. Structural-change proposal from one case → blocked for insufficient evidence.
15. Positive-edge replication across cases → eligible for experiment/promotion consideration.
16. Missing logs → mixed/uncertain attribution rather than invented story.
