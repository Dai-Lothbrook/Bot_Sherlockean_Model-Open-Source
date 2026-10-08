import os, sys, unittest
from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

from sherlock_information_engine.research_request import CoverageRisk, RequestType, SearchMode, TimeScope
from sherlock_information_engine.search_adapters import AskNewsAdapter, MockSearchAdapter, ProviderUnavailable, TavilyAdapter
from sherlock_information_engine.search_health import SearchHealthTracker
from sherlock_information_engine.search_models import CandidateAssessment, SearchResult
from sherlock_information_engine.search_orchestrator import SearchOrchestrator
from sherlock_information_engine.search_router import NativeToolRouter

UTC = timezone.utc

@dataclass
class Req:
    request_id: str = "rr_test"
    question_id: str = "q"
    requested_by_skill: str = "information_strategy_evidence"
    request_type: RequestType = RequestType.CURRENT_EVIDENCE
    target_uncertainty: str = "u"
    decision_dependency: str = "d"
    desired_information: str = "what happened"
    stop_condition: str = "stop"
    escalation_condition: str = "escalate"
    retrieval_policy_id: str = "staged_6_9_12_15_v0_1"
    forecast_run_id: str|None = "run"
    discriminating_observation: str|None = "primary confirmation"
    desired_source_families: tuple[str,...] = ()
    time_scope: TimeScope = field(default_factory=TimeScope)
    information_cutoff: datetime|None = None
    strict_temporal_cutoff: bool = False
    coverage_risks: tuple[CoverageRisk,...] = ()
    search_mode: SearchMode = SearchMode.TARGETED_THEN_BROADEN
    priority: object = "normal"
    domain_profile_id: str|None = None
    observability_concerns: tuple[str,...] = ()

class FakeTransport:
    def __init__(self, payload): self.payload = payload
    def request(self, **kwargs): return self.payload

def result(provider, i, *, pub=None, url=None):
    url = url or f"https://example{i}.com/item"
    return SearchResult(
        result_id=SearchResult.stable_id(provider, url, f"Title {i}"),
        provider=provider, query="q", title=f"Title {i}", url=url,
        publication_time=pub, retrieval_time=datetime(2026,1,1,tzinfo=UTC), snippet=f"snippet {i}",
    )

class ScriptedAssessor:
    def __init__(self, stages): self.stages = stages
    def assess(self, *, request, results, tier, duplicate_hits):
        return self.stages.get(tier, CandidateAssessment())

class Room4BTests(unittest.TestCase):
    def setUp(self):
        self.old_ask = os.environ.pop("ASKNEWS_API_KEY", None)
        self.old_tav = os.environ.pop("TAVILY_API_KEY", None)
    def tearDown(self):
        if self.old_ask is not None: os.environ["ASKNEWS_API_KEY"] = self.old_ask
        else: os.environ.pop("ASKNEWS_API_KEY", None)
        if self.old_tav is not None: os.environ["TAVILY_API_KEY"] = self.old_tav
        else: os.environ.pop("TAVILY_API_KEY", None)

    def test_asknews_adapter_normalizes(self):
        tr = FakeTransport({"as_dicts":[{"title":"A","article_url":"https://a.com/x","source_name":"Reuters","pub_date":"2026-01-02T03:04:05Z","summary":"s","similarity_score":0.8,"article_id":"id1"}]})
        out = AskNewsAdapter(api_key="secret-ask", transport=tr).search(request=Req(), query="query", limit=6)
        self.assertEqual(out.provider, "asknews")
        self.assertEqual(out.results[0].source, "Reuters")
        self.assertNotIn("secret-ask", repr(out))

    def test_tavily_adapter_normalizes(self):
        tr = FakeTransport({"results":[{"title":"Doc","url":"https://agency.gov/doc","content":"snippet","raw_content":"full","score":0.7,"published_date":"Tue, 11 Mar 2025 17:00:00 GMT","id":"x"}],"usage":{"credits":1},"request_id":"r"})
        out = TavilyAdapter(api_key="secret-tav", transport=tr).search(request=Req(), query="query", limit=6)
        self.assertEqual(out.results[0].provider, "tavily")
        self.assertEqual(out.cost_credits, 1.0)
        self.assertNotIn("secret-tav", repr(out))

    def test_provider_selection_current_geopolitics_prefers_asknews(self):
        adapters={"asknews":MockSearchAdapter("asknews"),"tavily":MockSearchAdapter("tavily")}
        self.assertEqual(NativeToolRouter().route(request=Req(domain_profile_id="geopolitics"), adapters=adapters)[0],"asknews")

    def test_provider_selection_resolver_prefers_tavily(self):
        adapters={"asknews":MockSearchAdapter("asknews"),"tavily":MockSearchAdapter("tavily")}
        req=Req(request_type=RequestType.RESOLVER_LOOKUP,search_mode=SearchMode.RESOLVER_LOOKUP)
        self.assertEqual(NativeToolRouter().route(request=req,adapters=adapters)[0],"tavily")

    def test_single_provider_search_stops_at_6(self):
        a=MockSearchAdapter("asknews",responses=([result("asknews",i) for i in range(10)],))
        out=SearchOrchestrator({"asknews":a}).retrieve(Req())
        self.assertEqual((len(out.accepted_results),out.tier_reached,a.calls),(6,6,1))

    def test_fallback_after_provider_failure(self):
        a=MockSearchAdapter("asknews",responses=((),),fail_on_calls=frozenset({1}))
        t=MockSearchAdapter("tavily",responses=([result("tavily",i) for i in range(6)],))
        out=SearchOrchestrator({"asknews":a,"tavily":t}).retrieve(Req(domain_profile_id="geopolitics"))
        self.assertEqual(len(out.accepted_results),6)
        self.assertIn("tavily",out.provider_history)

    def test_dual_provider_escalation(self):
        a=MockSearchAdapter("asknews",responses=([result("asknews",i) for i in range(6)],[result("asknews",i+20) for i in range(3)]))
        t=MockSearchAdapter("tavily",responses=([result("tavily",i+10) for i in range(3)],))
        out=SearchOrchestrator({"asknews":a,"tavily":t},assessor=ScriptedAssessor({6:CandidateAssessment(source_family_gap=True)})).retrieve(Req(domain_profile_id="geopolitics"))
        self.assertEqual((out.tier_reached,len(out.accepted_results)),(9,9))

    def test_6_to_9_escalation(self):
        a=MockSearchAdapter("asknews",responses=([result("asknews",i) for i in range(6)],[result("asknews",i+6) for i in range(3)]))
        out=SearchOrchestrator({"asknews":a},assessor=ScriptedAssessor({6:CandidateAssessment(missing_primary_source=True)})).retrieve(Req())
        self.assertEqual((out.tier_reached,len(out.accepted_results)),(9,9))

    def test_9_to_12_escalation(self):
        a=MockSearchAdapter("asknews",responses=([result("asknews",i) for i in range(6)],[result("asknews",i+6) for i in range(3)],[result("asknews",i+9) for i in range(3)]))
        assessor=ScriptedAssessor({6:CandidateAssessment(source_family_gap=True),9:CandidateAssessment(independent_sources_disagree=True)})
        out=SearchOrchestrator({"asknews":a},assessor=assessor).retrieve(Req())
        self.assertEqual((out.tier_reached,len(out.accepted_results)),(12,12))
        self.assertTrue(any(r.trigger=="escalated_to_12" for r in out.health_reports))

    def test_exceptional_15_ceiling_and_no_search_beyond(self):
        a=MockSearchAdapter("asknews",responses=([result("asknews",i) for i in range(6)],[result("asknews",i+6) for i in range(3)],[result("asknews",i+9) for i in range(3)],[result("asknews",i+12) for i in range(20)],[result("asknews",99)]))
        assessor=ScriptedAssessor({6:CandidateAssessment(source_family_gap=True),9:CandidateAssessment(material_ambiguity=True),12:CandidateAssessment(material_ambiguity=True,critical_pathway_untested=True)})
        out=SearchOrchestrator({"asknews":a},assessor=assessor).retrieve(Req())
        self.assertEqual((out.tier_reached,len(out.accepted_results),a.calls),(15,15,4))
        self.assertTrue(any(r.trigger=="escalated_to_15" for r in out.health_reports))

    def test_strict_cutoff_quarantines_future_and_unknown(self):
        cutoff=datetime(2025,1,10,tzinfo=UTC)
        t=MockSearchAdapter("tavily",responses=([result("tavily",1,pub=cutoff-timedelta(days=1)),result("tavily",2,pub=cutoff+timedelta(days=1)),result("tavily",3,pub=None)],))
        req=Req(request_type=RequestType.STRICT_CUTOFF_BACKTEST,search_mode=SearchMode.HISTORICAL_REFERENCE,strict_temporal_cutoff=True,information_cutoff=cutoff)
        out=SearchOrchestrator({"tavily":t}).retrieve(req)
        self.assertEqual((len(out.accepted_results),len(out.quarantined_results)),(1,2))

    def test_provider_failure_is_observable(self):
        a=MockSearchAdapter("asknews",fail_on_calls=frozenset({1}))
        out=SearchOrchestrator({"asknews":a}).retrieve(Req())
        self.assertTrue(any(e.event_type=="provider_error" for e in out.trace_events))

    def test_missing_api_key_behavior(self):
        with self.assertRaises(ProviderUnavailable): AskNewsAdapter(transport=FakeTransport({})).search(request=Req(),query="q",limit=1)
        with self.assertRaises(ProviderUnavailable): TavilyAdapter(transport=FakeTransport({})).search(request=Req(),query="q",limit=1)

    def test_health_report_trigger_at_20_calls(self):
        h=SearchHealthTracker(); report=None
        for _ in range(20): report=h.record_provider_call(provider="asknews",latency_ms=10.0)
        self.assertEqual((report.provider_call_count,report.trigger),(20,"20_provider_calls"))

    def test_no_api_secret_leakage_in_trace_or_exception(self):
        os.environ["ASKNEWS_API_KEY"]="TOPSECRET-ASK"
        out=AskNewsAdapter(transport=FakeTransport({"as_dicts":[]})).search(request=Req(),query="q",limit=1)
        self.assertNotIn("TOPSECRET-ASK",repr(out))
        os.environ.pop("ASKNEWS_API_KEY")
        with self.assertRaises(ProviderUnavailable) as ctx: AskNewsAdapter(transport=FakeTransport({})).search(request=Req(),query="q",limit=1)
        self.assertNotIn("TOPSECRET-ASK",str(ctx.exception))

class SourcePreferenceTests(unittest.TestCase):
    def test_profile_preferences_are_soft_hints_not_provider_whitelists(self):
        from sherlock_information_engine.source_preferences import preferences_for
        pref=preferences_for("russia_ukraine")
        self.assertIn("ISW",pref.preferred_sources)
        self.assertIn("Reuters",pref.preferred_sources)
        self.assertNotIn("asknews",pref.preferred_sources)
        self.assertNotIn("tavily",pref.preferred_sources)

if __name__=="__main__":
    unittest.main()
