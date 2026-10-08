import inspect
import json
import os
import sys
import unittest
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(__file__))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

import sherlock_information_engine.research_request as rr_module  # noqa: E402
from sherlock_information_engine import (  # noqa: E402
    DEFAULT_RETRIEVAL_POLICY_ID,
    CoverageRisk,
    DirectionalRole,
    IndependenceRequirement,
    ResearchRequest,
    RequestType,
    SearchMode,
    SignalClass,
    SignalPriority,
    TimeScope,
)


class ResearchRequestTests(unittest.TestCase):
    def _valid(self, **overrides):
        values = dict(
            question_id="q1",
            forecast_run_id="run1",
            requested_by_skill="information_strategy_evidence",
            request_type=RequestType.CURRENT_EVIDENCE,
            target_uncertainty="Is implementation underway?",
            decision_dependency="The forecast differs materially if implementation has begun.",
            desired_information="Current implementation status",
            discriminating_observation="Official implementation notice",
            desired_source_families=("official / primary",),
            search_mode=SearchMode.TARGETED_THEN_BROADEN,
            stop_condition="Stop when status is established or uncertainty becomes structural.",
            escalation_condition="Escalate on a material contradiction.",
        )
        values.update(overrides)
        return ResearchRequest.create(**values)

    def test_valid_research_request(self):
        request = self._valid()
        self.assertEqual(request.question_id, "q1")
        self.assertTrue(request.request_id.startswith("rr_"))

    def test_invalid_required_field(self):
        with self.assertRaisesRegex(ValueError, "target_uncertainty"):
            self._valid(target_uncertainty="   ")

    def test_pre_forecast_run_resolver_request(self):
        request = ResearchRequest.create(
            question_id="q2",
            requested_by_skill="resolution_audit",
            request_type=RequestType.RESOLVER_LOOKUP,
            target_uncertainty="Which official act qualifies?",
            decision_dependency="ResolutionContract is blocked.",
            desired_information="Authoritative resolver clarification",
            discriminating_observation="Official act satisfying the resolver criteria",
            desired_source_families=("official / primary", "legal / regulatory"),
            search_mode=SearchMode.RESOLVER_LOOKUP,
            stop_condition="Stop when the qualifying act is established.",
            escalation_condition="Escalate if formal sources conflict.",
        )
        self.assertIsNone(request.forecast_run_id)

    def test_strict_temporal_cutoff_requires_cutoff(self):
        with self.assertRaisesRegex(ValueError, "strict_temporal_cutoff"):
            self._valid(strict_temporal_cutoff=True)

    def test_strict_backtest_requires_strict_cutoff(self):
        with self.assertRaisesRegex(ValueError, "strict_cutoff_backtest"):
            self._valid(
                request_type=RequestType.STRICT_CUTOFF_BACKTEST,
                search_mode=SearchMode.HISTORICAL_REFERENCE,
                strict_temporal_cutoff=False,
            )

    def test_strict_cutoff_rejects_post_cutoff_publication_window(self):
        cutoff = datetime(2025, 1, 1, tzinfo=timezone.utc)
        with self.assertRaisesRegex(ValueError, "publication-time constraints"):
            self._valid(
                request_type=RequestType.STRICT_CUTOFF_BACKTEST,
                search_mode=SearchMode.HISTORICAL_REFERENCE,
                information_cutoff=cutoff,
                strict_temporal_cutoff=True,
                time_scope=TimeScope(
                    publication_time_end=datetime(2025, 1, 2, tzinfo=timezone.utc)
                ),
            )

    def test_strict_cutoff_accepts_pre_cutoff_window(self):
        cutoff = datetime(2025, 1, 1, tzinfo=timezone.utc)
        request = self._valid(
            request_type=RequestType.STRICT_CUTOFF_BACKTEST,
            search_mode=SearchMode.HISTORICAL_REFERENCE,
            information_cutoff=cutoff,
            strict_temporal_cutoff=True,
            time_scope=TimeScope(publication_time_end=cutoff),
        )
        self.assertTrue(request.strict_temporal_cutoff)

    def test_signal_taxonomy_values(self):
        self.assertEqual(
            {item.value for item in SignalClass},
            {"decisive", "accumulative", "sentinel", "disconfirming", "ordinary", "unknown"},
        )
        self.assertEqual(
            {item.value for item in DirectionalRole},
            {"supports_up", "supports_down", "neutral_or_contextual", "unknown"},
        )
        request = self._valid(
            signal_class=SignalClass.SENTINEL,
            directional_role=DirectionalRole.SUPPORTS_UP,
            signal_priority=SignalPriority.HIGH,
        )
        self.assertEqual(request.signal_class, SignalClass.SENTINEL)

    def test_default_retrieval_policy_reference(self):
        request = self._valid()
        self.assertEqual(request.retrieval_policy_id, "staged_6_9_12_15_v0_1")
        self.assertEqual(request.retrieval_policy_id, DEFAULT_RETRIEVAL_POLICY_ID)

    def test_source_family_preferences_are_open_and_preserved(self):
        families = (
            "official / primary",
            "company filing",
            "academic",
            "Observatory feed",
        )
        request = self._valid(desired_source_families=families)
        self.assertEqual(request.desired_source_families, families)

    def test_coverage_risk_values_and_normal_coverage_exclusivity(self):
        request = self._valid(
            coverage_risks=(CoverageRisk.UNDERCOVERED, CoverageRisk.SELECTIVE_DISCLOSURE)
        )
        self.assertIn(CoverageRisk.UNDERCOVERED, request.coverage_risks)
        with self.assertRaisesRegex(ValueError, "normally_covered"):
            self._valid(
                coverage_risks=(CoverageRisk.NORMALLY_COVERED, CoverageRisk.REPORTING_BIAS)
            )

    def test_rival_request_requires_discriminating_observation(self):
        with self.assertRaisesRegex(ValueError, "discriminating_observation"):
            self._valid(
                request_type=RequestType.RIVAL_FALSIFICATION,
                search_mode=SearchMode.RIVAL_OR_FALSIFICATION,
                discriminating_observation=None,
            )

    def test_monitoring_request_requires_signpost(self):
        with self.assertRaisesRegex(ValueError, "linked_signpost"):
            self._valid(
                request_type=RequestType.MONITORING_SIGNPOST,
                search_mode=SearchMode.MONITORING_FOLLOWUP,
                linked_signpost=None,
            )

    def test_serialization_round_trip(self):
        cutoff = datetime(2026, 9, 30, tzinfo=timezone.utc)
        request = self._valid(
            linked_hypothesis_ids=("h1", "h2"),
            linked_reference_class_ids=("rc1",),
            signal_class=SignalClass.ACCUMULATIVE,
            directional_role=DirectionalRole.SUPPORTS_UP,
            desired_source_families=("official / primary", "credible journalism"),
            information_cutoff=cutoff,
            independence_requirement=IndependenceRequirement.PREFER_INDEPENDENT,
            observability_concerns=("publication_lag",),
            coverage_risks=(CoverageRisk.LANGUAGE_OR_GEOGRAPHIC_BIAS,),
            domain_profile_id="geopolitics",
        )
        payload = request.to_dict()
        json.dumps(payload)
        restored = ResearchRequest.from_dict(payload)
        self.assertEqual(restored.to_dict(), payload)

    def test_no_provider_name_or_api_key_required(self):
        fields = ResearchRequest.__dataclass_fields__
        for forbidden in ("provider", "provider_name", "api_key", "asknews_api_key", "tavily_api_key"):
            self.assertNotIn(forbidden, fields)
        request = self._valid()
        self.assertIsInstance(request, ResearchRequest)
        source = inspect.getsource(rr_module)
        self.assertNotIn("ASKNEWS_API_KEY", source)
        self.assertNotIn("TAVILY_API_KEY", source)
        self.assertNotIn(".env", source)

    def test_no_probability_update_or_evidence_card_fields(self):
        fields = ResearchRequest.__dataclass_fields__
        for forbidden in (
            "probability",
            "probability_update",
            "probability_change",
            "evidence_card",
            "evidence_weight",
        ):
            self.assertNotIn(forbidden, fields)
        self.assertNotIn("ProbabilityUpdate", rr_module.__dict__)
        self.assertNotIn("EvidenceCard", rr_module.__dict__)

    def test_no_retrieval_budget_or_count_fields(self):
        fields = ResearchRequest.__dataclass_fields__
        for forbidden in (
            "query_count",
            "max_queries",
            "provider_count",
            "max_providers",
            "result_count",
            "max_results",
            "retrieval_budget",
            "outlet_list",
        ):
            self.assertNotIn(forbidden, fields)


if __name__ == "__main__":
    unittest.main()
