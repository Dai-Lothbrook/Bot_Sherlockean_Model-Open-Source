from __future__ import annotations
from dataclasses import dataclass, field

from .search_adapters import SearchAdapter, SearchAdapterError, ProviderUnavailable
from .search_health import SearchHealthTracker
from .search_models import CandidateAssessment, CutoffDisposition, QuarantinedResult, RetrievalOutcome, SearchResult
from .search_observability import SearchTrace, SearchTraceEvent
from .search_policy import CandidateAssessor, LightweightCandidateAssessor, StagedRetrievalPolicy
from .search_router import NativeToolRouter, ToolRouter
from .source_preferences import preferences_for

def _request_id(request: object) -> str:
    return str(getattr(request, "request_id", "unknown_request"))

@dataclass
class DefaultQueryPlanner:
    def plan(self, *, request: object, tier: int) -> str:
        pieces = [str(getattr(request, "desired_information", "")).strip()]
        discrim = getattr(request, "discriminating_observation", None)
        if discrim:
            pieces.append(f"Discriminating observation: {discrim}")
        if tier >= 9:
            pieces.append("Include missing primary/independent/source-family coverage.")
        if tier >= 12:
            pieces.append("Focus on unresolved ambiguity and credible disagreement.")
        profile = preferences_for(getattr(request, "domain_profile_id", None))
        requested_families = tuple(getattr(request, "desired_source_families", ()) or ())
        preferred_families = tuple(dict.fromkeys(requested_families + profile.preferred_families))
        if preferred_families:
            pieces.append("Prefer source families when relevant: " + ", ".join(preferred_families))
        if profile.preferred_sources:
            pieces.append("Soft source hints, not whitelist: " + ", ".join(profile.preferred_sources))
        if tier >= 15:
            pieces.append("Exceptional final pass: test remaining critical pathway.")
        return " | ".join(x for x in pieces if x)

@dataclass
class SearchOrchestrator:
    adapters: dict[str, SearchAdapter]
    router: ToolRouter = field(default_factory=NativeToolRouter)
    policy: StagedRetrievalPolicy = field(default_factory=StagedRetrievalPolicy)
    assessor: CandidateAssessor = field(default_factory=LightweightCandidateAssessor)
    planner: DefaultQueryPlanner = field(default_factory=DefaultQueryPlanner)
    health: SearchHealthTracker = field(default_factory=SearchHealthTracker)

    def retrieve(self, request: object) -> RetrievalOutcome:
        if getattr(request, "retrieval_policy_id", self.policy.policy_id) != self.policy.policy_id:
            raise ValueError(f"unsupported retrieval_policy_id: {getattr(request, 'retrieval_policy_id', None)}")

        trace = SearchTrace()
        health_reports = []
        request_id = _request_id(request)
        provider_order = tuple(self.router.route(request=request, adapters=self.adapters))
        trace.emit(SearchTraceEvent(event_type="routing_decision", request_id=request_id, metadata={"provider_order": provider_order}))

        if not provider_order:
            self.health.record_request_complete(candidate_count=0, final_tier=6)
            return RetrievalOutcome(request_id, (), (), (), (), 6, (), True, tuple(trace.events), ())

        accepted = []
        quarantined = []
        seen_urls = set()
        duplicate_hits = 0
        query_history = []
        provider_history = []
        all_escalation_reasons = []
        current_tier = 6
        assessment = CandidateAssessment()

        while True:
            query = self.planner.plan(request=request, tier=current_tier)
            query_history.append(query)
            stage_order = provider_order
            if current_tier > 6 and len(provider_order) > 1:
                stage_order = provider_order[1:] + provider_order[:1]

            for provider_name in stage_order:
                if len(accepted) >= current_tier:
                    break
                adapter = self.adapters[provider_name]
                remaining = max(1, current_tier - len(accepted))
                provider_history.append(provider_name)
                try:
                    response = adapter.search(request=request, query=query, limit=remaining)
                    report = self.health.record_provider_call(provider=provider_name, latency_ms=response.latency_ms, failed=False, retry_count=response.retry_count, cost_credits=response.cost_credits)
                    if report is not None:
                        health_reports.append(report)
                    trace.emit(SearchTraceEvent(event_type="provider_call", request_id=request_id, provider=provider_name, query=query, returned_result_count=len(response.results), candidate_count=len(accepted), tier=current_tier, latency_ms=response.latency_ms, retries=response.retry_count, cost_credits=response.cost_credits))
                    rejected_this_call = 0
                    for result in response.results:
                        disposition = self._cutoff_disposition(request, result)
                        if disposition is not CutoffDisposition.ACCEPTED:
                            quarantined.append(QuarantinedResult(result=result, disposition=disposition, reason=disposition.value))
                            rejected_this_call += 1
                            continue
                        canonical = result.url.strip().lower()
                        if canonical in seen_urls:
                            duplicate_hits += 1
                            continue
                        seen_urls.add(canonical)
                        accepted.append(result)
                        if len(accepted) >= current_tier:
                            break
                    if rejected_this_call:
                        trace.emit(SearchTraceEvent(event_type="cutoff_quarantine", request_id=request_id, provider=provider_name, query=query, cutoff_rejections=rejected_this_call, tier=current_tier))
                except (ProviderUnavailable, SearchAdapterError, RuntimeError) as exc:
                    report = self.health.record_provider_call(provider=provider_name, latency_ms=0.0, failed=True)
                    if report is not None:
                        health_reports.append(report)
                    trace.emit(SearchTraceEvent(event_type="provider_error", request_id=request_id, provider=provider_name, query=query, tier=current_tier, error_type=type(exc).__name__))
                    continue

            assessment = self.assessor.assess(request=request, results=tuple(accepted), tier=current_tier, duplicate_hits=duplicate_hits)
            next_tier, reasons = self.policy.next_tier(current_tier=current_tier, assessment=assessment)
            if next_tier is None:
                break
            all_escalation_reasons.extend(reasons)
            trace.emit(SearchTraceEvent(event_type="tier_escalation", request_id=request_id, tier=next_tier, escalation_reason=";".join(reasons), candidate_count=len(accepted)))
            report = self.health.record_escalation(next_tier, reasons)
            if report is not None:
                health_reports.append(report)
            current_tier = next_tier

        accepted = accepted[:15]
        residual = current_tier == 15
        self.health.record_request_complete(candidate_count=len(accepted), final_tier=current_tier, duplicate_rate=assessment.duplicate_rate, common_origin_rate=assessment.common_origin_rate)
        trace.emit(SearchTraceEvent(event_type="request_complete", request_id=request_id, candidate_count=len(accepted), tier=current_tier, metadata={"residual_uncertainty": residual}))
        return RetrievalOutcome(request_id, tuple(query_history), tuple(provider_history), tuple(accepted), tuple(quarantined), current_tier, tuple(all_escalation_reasons), residual, tuple(trace.events), tuple(health_reports))

    @staticmethod
    def _cutoff_disposition(request: object, result: SearchResult) -> CutoffDisposition:
        if not getattr(request, "strict_temporal_cutoff", False):
            return CutoffDisposition.ACCEPTED
        cutoff = getattr(request, "information_cutoff", None)
        if cutoff is None:
            raise ValueError("strict temporal cutoff requires information_cutoff")
        if result.publication_time is None:
            return CutoffDisposition.UNKNOWN_PUBLICATION_TIME
        if result.publication_time > cutoff:
            return CutoffDisposition.FUTURE_PUBLISHED
        return CutoffDisposition.ACCEPTED
