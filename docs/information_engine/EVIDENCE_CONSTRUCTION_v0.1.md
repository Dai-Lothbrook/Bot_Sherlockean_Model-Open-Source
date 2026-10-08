# ROOM 4D — Evidence Construction v0.1

**Status:** `ROOM 4D = IMPLEMENTED DRAFT`  
**Room 4:** `NOT FROZEN`

Room 4D is the final stage of Room 4. It converts Room 4C `ProcessedSource` objects into canonical Room 2 `EvidenceCard` objects and stops before probability translation.

## Contract

Input:

`ResearchRequest + ProcessedSource[]`

Output:

`EvidenceCard[] + EvidenceConstructionTelemetry`

The constructor emits dictionaries that are tested against the existing canonical EvidenceCard v0.1 schema. The test fixture is an exact compressed snapshot of that schema; Room 4D does not define or replace a schema.

## Atomicity

Default: `one EvidenceCard = one coherent atomic evidentiary claim`.

When Room 4C/provider metadata supplies `atomic_claims`, unrelated claims are split into separate cards. Otherwise the normalized Room 4C claim is used as the atomic unit.

## Quality versus diagnosticity

Quality dimensions and diagnosticity remain separate. No master evidence score is created. Only the canonical dimensions are used:

Access, Directness, Reliability, Independence, Corroboration, Specificity, Temporal Relevance, Manipulation Risk, Mechanism Proximity, Diagnosticity.

Selective assessment is intentional:
- omitted = not assessed / not justified;
- `unknown` = explicitly considered but unresolved.

## Provenance and dependence

Room 4C origin clusters feed canonical `deduplication.independence_cluster_id`.

Same-claim sources from distinct origins may form an `independent_bundle`; derivative/common-origin reporting remains dependent rather than being counted as multiple independent evidence units.

Traceability is preserved in `extensions.room4_lineage`:

`ResearchRequest → SearchResult → ProcessedSource → EvidenceCard`.

## Hypothesis relationships

`EvidenceCard.hypothesis_relationships` uses the canonical relationship, direction, qualitative characterization strength, and rationale fields.

Room 4D does not invent a relationship merely because a hypothesis is linked to the ResearchRequest. It constructs one only from explicit structured claim/source metadata.

Qualitative strength is never translated into probability points here.

## Contradictions

Credible Room 4C contradiction groups produce separate cards. Room 4D links them through canonical `consistency_state` and `conflicting_evidence_card_ids`.

No consensus is manufactured.

## Temporal / observability handling

Room 4D preserves canonical temporal role and carries underreporting, selective disclosure, opacity, attribution, verification, and reporting-bias uncertainty into `assessment_uncertainty` and extensions.

Observed reporting frequency is never treated as true incidence.

## Telemetry

`EvidenceConstructionTelemetry` exposes:
- processed sources received;
- groups considered;
- cards created/rejected;
- atomicity splits;
- dimensions assessed/omitted;
- hypothesis relationships;
- contradiction cards;
- errors.

## Hard boundary with Skill 6

Room 4D ends at EvidenceCard construction. It does not create ProbabilityUpdate, probability deltas, forecasts, calibration, human overrides, or Postmortems. Probability translation belongs downstream in Skill 6.
