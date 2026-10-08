from __future__ import annotations
from dataclasses import dataclass
from typing import Protocol, Sequence

from .search_models import CandidateAssessment, SearchResult

POLICY_ID = "staged_6_9_12_15_v0_1"
TIERS = (6, 9, 12, 15)

class CandidateAssessor(Protocol):
    def assess(
        self,
        *,
        request: object,
        results: Sequence[SearchResult],
        tier: int,
        duplicate_hits: int,
    ) -> CandidateAssessment: ...

@dataclass
class LightweightCandidateAssessor:
    """Room 4B-only assessment.

    This intentionally does not infer common origin, adjudicate contradictions, or assign
    EvidenceCard quality. Those belong to 4C/4D.
    """

    def assess(self, *, request, results, tier, duplicate_hits):
        total = len(results) + duplicate_hits
        duplicate_rate = (duplicate_hits / total) if total else 0.0
        risks = {getattr(x, "value", str(x)) for x in getattr(request, "coverage_risks", ())}
        return CandidateAssessment(
            duplicate_rate=duplicate_rate,
            duplicate_concentration=duplicate_rate >= 0.40 and total >= 3,
            discriminating_observation_missing=bool(
                getattr(request, "discriminating_observation", None) and not results
            ),
            environment_undercovered="undercovered" in risks,
            environment_selective="selective_disclosure" in risks,
            observability_poor=bool(getattr(request, "observability_concerns", ())) and not results,
            high_risk_high_value=getattr(getattr(request, "priority", None), "value", getattr(request, "priority", None)) == "urgent",
        )

@dataclass(frozen=True, slots=True)
class StagedRetrievalPolicy:
    policy_id: str = POLICY_ID

    def next_tier(self, *, current_tier: int, assessment: CandidateAssessment) -> tuple[int | None, tuple[str, ...]]:
        if current_tier == 6:
            reasons = _reasons_to_9(assessment)
            return (9, reasons) if reasons else (None, ())
        if current_tier == 9:
            reasons = _reasons_to_12(assessment)
            return (12, reasons) if reasons else (None, ())
        if current_tier == 12:
            reasons = _reasons_to_15(assessment)
            return (15, reasons) if reasons else (None, ())
        return None, ()

def _reasons_to_9(a: CandidateAssessment) -> tuple[str, ...]:
    reasons = []
    if a.duplicate_concentration: reasons.append("duplicate_or_common_origin_concentration")
    if a.missing_primary_source: reasons.append("missing_primary_or_authoritative_source")
    if a.unresolved_material_contradiction: reasons.append("unresolved_material_contradiction")
    if a.discriminating_observation_missing: reasons.append("discriminating_observation_missing")
    if a.rival_insufficiently_tested: reasons.append("rival_hypothesis_insufficiently_tested")
    if a.source_family_gap: reasons.append("source_family_gap")
    return tuple(reasons)

def _reasons_to_12(a: CandidateAssessment) -> tuple[str, ...]:
    reasons = []
    if a.material_ambiguity: reasons.append("material_ambiguity_remains")
    if a.independent_sources_disagree: reasons.append("independent_credible_sources_disagree")
    if a.environment_undercovered: reasons.append("information_environment_undercovered")
    if a.environment_noisy: reasons.append("information_environment_noisy")
    if a.environment_selective: reasons.append("information_environment_selective")
    if a.environment_adversarial: reasons.append("information_environment_adversarial")
    return tuple(reasons)

def _reasons_to_15(a: CandidateAssessment) -> tuple[str, ...]:
    reasons = []
    if a.material_ambiguity: reasons.append("material_ambiguity_remains")
    if a.high_risk_high_value: reasons.append("high_risk_high_value_request")
    if a.observability_poor: reasons.append("poor_observability")
    if a.unresolved_material_contradiction: reasons.append("contradiction_not_characterized")
    if a.critical_pathway_untested: reasons.append("critical_pathway_untested")
    return tuple(reasons)
