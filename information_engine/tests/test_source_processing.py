import os
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from sherlock_information_engine import ResearchRequest, RequestType, SearchMode, TimeScope
from sherlock_information_engine.search_health import SearchHealthTracker
from sherlock_information_engine.search_models import SearchResult
from sherlock_information_engine.source_processing import (
    ProcessingDecision,
    SourceLayer,
    SourceProcessor,
    TemporalValidity,
)

UTC = timezone.utc


def request(**kwargs):
    base = dict(
        question_id="q4c",
        forecast_run_id="run4c",
        requested_by_skill="information_strategy_evidence",
        request_type=RequestType.CURRENT_EVIDENCE,
        target_uncertainty="whether implementation has begun",
        decision_dependency="forecast changes if implementation begins",
        desired_information="official implementation status and independent confirmation",
        discriminating_observation="official implementation notice confirming implementation began",
        desired_source_families=("official / primary", "credible journalism"),
        stop_condition="stop",
        escalation_condition="escalate",
    )
    base.update(kwargs)
    return ResearchRequest.create(**base)


def sr(idx, *, url=None, title=None, snippet=None, content=None, source="Reuters", pub=None, event=None, metadata=None):
    url = url or f"https://example{idx}.com/story"
    title = title or f"Implementation status update {idx}"
    snippet = snippet if snippet is not None else "Official implementation notice says implementation began."
    return SearchResult(
        result_id=f"sr_{idx}",
        provider="mock",
        query="implementation status",
        title=title,
        url=url,
        source=source,
        publication_time=pub or datetime(2026, 1, 3, tzinfo=UTC),
        retrieval_time=datetime(2026, 1, 4, tzinfo=UTC),
        event_time=event,
        snippet=snippet,
        content=content,
        raw_metadata=metadata or {},
    )


class SourceProcessingTests(unittest.TestCase):
    def test_exact_duplicate_url(self):
        out = SourceProcessor().process(
            request=request(),
            results=[
                sr(1, url="https://example.com/a?utm_source=x"),
                sr(2, url="https://example.com/a"),
            ],
        )
        self.assertEqual(out.yield_metrics.exact_duplicate_count, 1)
        self.assertEqual(out.rejected_sources[0].decision, ProcessingDecision.REJECTED_EXACT_DUPLICATE)

    def test_practical_near_duplicate(self):
        a = sr(1, url="https://one.com/a", snippet="Official implementation notice confirms implementation began in the region on Tuesday.")
        b = sr(2, url="https://two.com/b", snippet="Official implementation notice confirms implementation began in the region on Tuesday, officials said.")
        out = SourceProcessor().process(request=request(), results=[a, b])
        self.assertEqual(out.yield_metrics.near_duplicate_count, 1)

    def test_common_origin_and_derivative(self):
        a = sr(1, source="Outlet A", metadata={"original_source":"Reuters","derivative":True})
        b = sr(2, source="Outlet B", url="https://b.com/x", snippet="Different wording: according to Reuters, implementation began.")
        out = SourceProcessor().process(request=request(), results=[a, b])
        self.assertGreaterEqual(out.yield_metrics.derivative_or_common_origin_count, 2)
        self.assertEqual(out.processed_sources[0].source_layer, SourceLayer.DERIVATIVE)

    def test_primary_vs_derivative(self):
        primary = sr(1, url="https://agency.gov/notice", source="Agency", metadata={"source_type":"official"})
        derivative = sr(2, url="https://news.com/story", source="News", metadata={"original_source":"Agency","derivative":True})
        out = SourceProcessor().process(request=request(), results=[primary, derivative])
        self.assertEqual(out.processed_sources[0].source_layer, SourceLayer.PRIMARY)
        self.assertEqual(out.processed_sources[1].source_layer, SourceLayer.DERIVATIVE)

    def test_strict_cutoff_future_is_rejected(self):
        cutoff = datetime(2025, 1, 10, tzinfo=UTC)
        req = request(
            request_type=RequestType.STRICT_CUTOFF_BACKTEST,
            search_mode=SearchMode.HISTORICAL_REFERENCE,
            strict_temporal_cutoff=True,
            information_cutoff=cutoff,
            time_scope=TimeScope(publication_time_end=cutoff),
        )
        out = SourceProcessor().process(request=req, results=[sr(1, pub=cutoff + timedelta(days=1))])
        self.assertEqual(out.yield_metrics.strict_cutoff_rejection_count, 1)
        self.assertEqual(out.processed_sources[0].temporal_validity, TemporalValidity.FUTURE_PUBLISHED)

    def test_missing_timestamp_under_strict_cutoff_is_rejected(self):
        cutoff = datetime(2025, 1, 10, tzinfo=UTC)
        req = request(
            request_type=RequestType.STRICT_CUTOFF_BACKTEST,
            search_mode=SearchMode.HISTORICAL_REFERENCE,
            strict_temporal_cutoff=True,
            information_cutoff=cutoff,
            time_scope=TimeScope(publication_time_end=cutoff),
        )
        item = SearchResult(
            result_id="sr_x", provider="mock", query="q", title="Implementation status",
            url="https://x.com", publication_time=None,
            retrieval_time=datetime(2025,1,9,tzinfo=UTC),
            snippet="Official implementation notice confirms implementation began.",
        )
        out = SourceProcessor().process(request=req, results=[item])
        self.assertEqual(out.yield_metrics.missing_timestamp_rejection_count, 1)
        self.assertEqual(out.processed_sources[0].decision, ProcessingDecision.REJECTED_MISSING_TIMESTAMP)

    def test_irrelevant_topical_match_is_rejected(self):
        item = sr(
            1,
            title="General artificial intelligence conference",
            snippet="Speakers discussed innovation, jobs, creativity, and education trends.",
            source="Conference Blog",
        )
        out = SourceProcessor().process(request=request(), results=[item])
        self.assertEqual(out.yield_metrics.irrelevant_rejection_count, 1)
        self.assertFalse(out.processed_sources[0].survived)

    def test_credible_contradiction_is_preserved(self):
        yes = sr(
            1, url="https://agency.gov/yes", source="Agency",
            snippet="Official implementation notice confirms implementation began.",
            metadata={"source_type":"official","claim_key":"implementation_started","claim_polarity":"yes"},
        )
        no = sr(
            2, url="https://court.gov/no", source="Court",
            snippet="Court order says implementation has not legally begun.",
            metadata={"source_type":"official","claim_key":"implementation_started","claim_polarity":"no"},
        )
        out = SourceProcessor().process(request=request(), results=[yes, no])
        self.assertEqual(out.yield_metrics.contradiction_group_count, 1)
        self.assertEqual({x.contradiction_polarity for x in out.survived_sources}, {"yes","no"})

    def test_source_family_handling(self):
        out = SourceProcessor().process(
            request=request(domain_profile_id="macroeconomics"),
            results=[sr(1, url="https://www.bls.gov/news.release/x.htm", source="BLS")],
        )
        self.assertEqual(out.processed_sources[0].source_family, "official / primary")

    def test_ai_incident_observability_flags(self):
        req = request(domain_profile_id="ai_incidents", observability_concerns=("non_disclosure",))
        out = SourceProcessor().process(request=req, results=[sr(1, source="AI Incident Observatory", event=None)])
        flags = out.processed_sources[0].observability_flags
        self.assertIn("non_disclosure", flags)
        self.assertIn("observatory_source", flags)
        self.assertIn("missing_event_time", flags)

    def test_malformed_input(self):
        bad = SearchResult(
            result_id="", provider="mock", query="q", title="bad", url="",
            retrieval_time=datetime(2026,1,1,tzinfo=UTC),
        )
        out = SourceProcessor().process(request=request(), results=[bad])
        self.assertEqual(out.yield_metrics.malformed_rejection_count, 1)
        self.assertEqual(out.processed_sources[0].decision, ProcessingDecision.REJECTED_MALFORMED)

    def test_processing_yield_telemetry_and_health_hook(self):
        a = sr(1, url="https://agency.gov/a", source="Agency", metadata={"source_type":"official"})
        b = sr(2, url="https://agency.gov/a?utm_source=x", source="Agency")
        c = sr(3, url="https://news.com/c", source="Reuters")
        out = SourceProcessor().process(request=request(), results=[a,b,c])
        metrics = out.yield_metrics
        self.assertEqual(metrics.candidate_results_received, 3)
        self.assertGreaterEqual(metrics.unique_origin_count, 1)
        self.assertGreaterEqual(metrics.materially_relevant_count, 1)
        health = SearchHealthTracker()
        health.record_source_processing_yield(metrics)
        report = health.report()
        self.assertEqual(report.duplicate_rate, metrics.duplicate_rate)
        self.assertEqual(report.common_origin_rate, metrics.common_origin_rate)


if __name__ == "__main__":
    unittest.main()
