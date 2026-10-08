from __future__ import annotations
from collections import Counter
from dataclasses import dataclass, field
from typing import Mapping

@dataclass(frozen=True, slots=True)
class SearchHealthReport:
    provider_call_count: int
    asknews_calls: int
    tavily_calls: int
    provider_split: Mapping[str, int]
    average_candidate_sources_per_request: float
    stop_tier_percentages: Mapping[int, float]
    provider_failure_rate: float
    retry_rate: float
    average_latency_ms: float
    cost_credits_by_provider: Mapping[str, float]
    recurrent_escalation_reasons: Mapping[str, int]
    duplicate_rate: float | None = None
    common_origin_rate: float | None = None
    trigger: str = "manual"

@dataclass
class SearchHealthTracker:
    provider_calls: int = 0
    calls_by_provider: Counter = field(default_factory=Counter)
    failures: int = 0
    retries: int = 0
    latencies_ms: list[float] = field(default_factory=list)
    costs: Counter = field(default_factory=Counter)
    request_candidate_counts: list[int] = field(default_factory=list)
    final_tiers: Counter = field(default_factory=Counter)
    escalation_reasons: Counter = field(default_factory=Counter)
    latest_duplicate_rate: float | None = None
    latest_common_origin_rate: float | None = None

    def record_provider_call(self, *, provider, latency_ms, failed=False, retry_count=0, cost_credits=None):
        self.provider_calls += 1
        self.calls_by_provider[provider] += 1
        self.failures += int(bool(failed))
        self.retries += int(retry_count or 0)
        if latency_ms is not None:
            self.latencies_ms.append(float(latency_ms))
        if cost_credits is not None:
            self.costs[provider] += float(cost_credits)
        if self.provider_calls % 20 == 0:
            return self.report(trigger="20_provider_calls")
        return None

    def record_escalation(self, tier: int, reasons: tuple[str, ...]):
        self.escalation_reasons.update(reasons)
        if tier in {12, 15}:
            return self.report(trigger=f"escalated_to_{tier}")
        return None

    def record_request_complete(self, *, candidate_count, final_tier, duplicate_rate=None, common_origin_rate=None):
        self.request_candidate_counts.append(int(candidate_count))
        self.final_tiers[int(final_tier)] += 1
        if duplicate_rate is not None:
            self.latest_duplicate_rate = float(duplicate_rate)
        if common_origin_rate is not None:
            self.latest_common_origin_rate = float(common_origin_rate)

    def record_source_processing_yield(self, yield_metrics) -> None:
        """Optional Room 4C hook; keeps 4B usable when source processing is absent."""
        duplicate_rate = getattr(yield_metrics, "duplicate_rate", None)
        common_origin_rate = getattr(yield_metrics, "common_origin_rate", None)
        if duplicate_rate is not None:
            self.latest_duplicate_rate = float(duplicate_rate)
        if common_origin_rate is not None:
            self.latest_common_origin_rate = float(common_origin_rate)

    def report(self, *, trigger="manual"):
        requests = len(self.request_candidate_counts)
        avg_candidates = sum(self.request_candidate_counts) / requests if requests else 0.0
        percentages = {
            tier: (self.final_tiers[tier] / requests * 100.0 if requests else 0.0)
            for tier in (6, 9, 12, 15)
        }
        avg_latency = sum(self.latencies_ms) / len(self.latencies_ms) if self.latencies_ms else 0.0
        failure_rate = self.failures / self.provider_calls * 100.0 if self.provider_calls else 0.0
        retry_rate = self.retries / self.provider_calls * 100.0 if self.provider_calls else 0.0
        return SearchHealthReport(
            provider_call_count=self.provider_calls,
            asknews_calls=self.calls_by_provider["asknews"],
            tavily_calls=self.calls_by_provider["tavily"],
            provider_split=dict(self.calls_by_provider),
            average_candidate_sources_per_request=avg_candidates,
            stop_tier_percentages=percentages,
            provider_failure_rate=failure_rate,
            retry_rate=retry_rate,
            average_latency_ms=avg_latency,
            cost_credits_by_provider=dict(self.costs),
            recurrent_escalation_reasons=dict(self.escalation_reasons),
            duplicate_rate=self.latest_duplicate_rate,
            common_origin_rate=self.latest_common_origin_rate,
            trigger=trigger,
        )
