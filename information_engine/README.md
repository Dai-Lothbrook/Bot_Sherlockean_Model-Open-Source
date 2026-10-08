# Sherlock Information Engine — Room 4A + 4B + 4C + 4D

Current draft flow:

`Room 3 epistemic need → ResearchRequest (4A) → Search / Retrieval (4B) → Source Processing (4C) → Evidence Construction (4D) → downstream Skill 6`

## Room 4A
Typed epistemic investigation request. No provider/API calls.

## Room 4B
Provider-agnostic AskNews/Tavily retrieval, native/JEV-routing boundary, staged 6→9→12→15 policy, strict-cutoff quarantine, observability, Search Health Reports, soft source preferences, and future Graphiti/Hindsight seams.

## Room 4C
`source_processing.py` provides provenance, temporal checks, duplicate/derivative/common-origin handling, source family/layer, relevance, contradiction preservation, observability flags, and search-yield telemetry.

## Room 4D
`evidence_construction.py` constructs canonical EvidenceCard dictionaries from surviving ProcessedSource objects. It handles atomicity, selective canonical evidence dimensions, independence/corroboration, hypothesis relationships, contradictions, observability uncertainty, lineage, and construction telemetry.

Room 4D stops at EvidenceCard. Probability translation belongs to Skill 6.

Documentation (in `docs/information_engine/` at the repository root):
- `docs/information_engine/RESEARCH_REQUEST_v0.1.md`
- `docs/information_engine/SEARCH_RETRIEVAL_v0.1.md`
- `docs/information_engine/SOURCE_PROCESSING_v0.1.md`
- `docs/information_engine/EVIDENCE_CONSTRUCTION_v0.1.md`

**ROOM 4A = IMPLEMENTED DRAFT**  
**ROOM 4B = IMPLEMENTED DRAFT**  
**ROOM 4C = IMPLEMENTED DRAFT**  
**ROOM 4D = IMPLEMENTED DRAFT**  
**ROOM 4 = NOT FROZEN**

Tests: `PYTHONPATH=information_engine/src python -m unittest discover -s information_engine/tests -v` (requires `jsonschema`; see `pyproject.toml`).

> Implementation status: these modules are draft code exercised by unit tests only. No live AskNews or Tavily call has been made from this repository; provider adapters require your own API keys (see `.env.example`).
