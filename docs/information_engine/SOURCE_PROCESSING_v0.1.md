# ROOM 4C — Source Processing v0.1

**Status:** `ROOM 4C = IMPLEMENTED DRAFT`  
**Room 4:** `NOT FROZEN`

Room 4C consumes normalized `SearchResult[]` from Room 4B and applies a conservative information sieve before Room 4D Evidence Construction.

## Input / output

Input:
- one Room 4A `ResearchRequest`;
- normalized Room 4B `SearchResult[]`.

Output:
- `ProcessedSource[]`;
- survived/rejected partitions;
- `SourceProcessingYield` telemetry.

`ProcessedSource` is a runtime object, not a Room 2 canonical object.

## Processing

Room 4C preserves/classifies provenance, event/publication/retrieval time, strict-cutoff validity, exact and practical near-duplicates, explicit/suspected derivative reporting, upstream/common-origin clusters, source layer/family, request relevance, discriminating-observation relation, contradiction groups, observability/coverage flags, and survival/rejection reasons.

## Common-origin discipline

Room 4C does not claim to solve full provenance graphs. A common origin is assigned only from explicit metadata, explicit upstream source, syndication/derivative flags, or strong textual cues such as "according to Reuters". Multiple URLs are never automatically treated as independent evidence.

## Contradictions

Credible contradictions are preserved. The baseline groups contradictions when provider/runtime metadata supplies a common `claim_key` or `contradiction_group` and differing `claim_polarity` values. Room 4C does not adjudicate which side is true.

## Relevance

The v0.1 baseline uses conservative lexical overlap against target uncertainty, desired information, and discriminating observation. This is a replaceable runtime heuristic, not a source-quality weight.

## Source handling

Profiles remain attention guidance only. Official/legal/statistical sources can be classified as primary where appropriate; Russia/Ukraine specialist sources remain identifiable without becoming whitelisted truth; Observatory content is simply another attributable source; AI-incident requests propagate observability/undercoverage flags.

## Strict cutoff

Room 4C re-checks temporal discipline as defense in depth:
- post-cutoff publication is rejected;
- missing publication time under strict cutoff is rejected;
- event time remains distinct from publication time.

## Search-yield telemetry

`SourceProcessingYield` exposes candidate count, unique origins, exact/near duplicates, derivative/common-origin count, materially relevant count, independent-origin corroboration count, contradiction-group count, cutoff rejections, missing timestamp rejections, and malformed/irrelevant counts.

`SearchHealthTracker.record_source_processing_yield()` is an optional Room 4B hook for duplicate/common-origin rates.

## Hard boundaries

Room 4C does not create `EvidenceCard`, create `ProbabilityUpdate`, decide forecast direction, map evidence to percentage points, silently resolve contradictions, or require JEV/Graphiti/Hindsight.
