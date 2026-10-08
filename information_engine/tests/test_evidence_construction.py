import base64, gzip, json, sys, unittest
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
from jsonschema import Draft202012Validator

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"src"
if str(SRC) not in sys.path: sys.path.insert(0,str(SRC))

from sherlock_information_engine.evidence_construction import EvidenceConstructor, CANONICAL_EVIDENCE_DIMENSIONS
from sherlock_information_engine.source_processing import (
    DiscriminatingRelation, DuplicateRelationship, ProcessedSource, ProcessingDecision,
    RelevanceLevel, SourceLayer, TemporalValidity,
)

UTC=timezone.utc
FIXTURE=Path(__file__).with_name("fixtures")/"evidence_card.schema.json.gz.b64"
SCHEMA=json.loads(gzip.decompress(base64.b64decode(FIXTURE.read_text().strip())).decode())
VALIDATOR=Draft202012Validator(SCHEMA)

def req(**kw):
    d=dict(request_id="rr1",question_id="q1",forecast_run_id="run1",
           request_type=SimpleNamespace(value="current_evidence"),
           signal_class=SimpleNamespace(value="ordinary"))
    d.update(kw); return SimpleNamespace(**d)

def ps(i, **kw):
    d=dict(
        processed_source_id=f"ps{i}",request_id="rr1",search_result_id=f"sr{i}",
        provider="mock",query="q",title="Implementation status",
        url=f"https://x{i}.com/a",canonical_url=f"https://x{i}.com/a",
        source_name="Reuters",author=None,publication_time=datetime(2026,1,2,tzinfo=UTC),
        event_time=None,retrieval_time=datetime(2026,1,3,tzinfo=UTC),language="en",geography=None,
        normalized_claim="Implementation has begun.",snippet="Implementation has begun.",content=None,
        source_family="credible journalism",source_layer=SourceLayer.SECONDARY,
        original_upstream_source=None,origin_cluster_id=f"o{i}",
        duplicate_relationship=DuplicateRelationship.ORIGINAL,related_search_result_ids=(),
        temporal_validity=TemporalValidity.VALID,relevance=RelevanceLevel.HIGH,relevance_reason="high",
        discriminating_relation=DiscriminatingRelation.DIRECT,contradiction_group_id=None,
        contradiction_polarity=None,observability_flags=(),decision=ProcessingDecision.SURVIVED,
        decision_reason="survived",raw_metadata_reference=None,raw_metadata={})
    d.update(kw); return ProcessedSource(**d)

class EvidenceConstructionTests(unittest.TestCase):
    def valid(self,card):
        errors=list(VALIDATOR.iter_errors(card))
        self.assertEqual(errors,[],msg="\n".join(str(e) for e in errors))

    def test_authoritative_primary(self):
        c=EvidenceConstructor().construct(request=req(),processed_sources=[
            ps(1,source_name="Agency",url="https://agency.gov/a",source_layer=SourceLayer.PRIMARY,
               source_family="official / primary",raw_metadata={"track_record_reliability":"high"})
        ],created_at=datetime(2026,1,4,tzinfo=UTC)).evidence_cards[0]
        self.assertEqual(c["source_provenance"]["source_layer"],"primary")
        self.assertEqual(c["evidence_dimensions"]["directness"]["assessment"],"direct")
        self.valid(c)

    def test_derivative_cluster(self):
        a=ps(1,source_layer=SourceLayer.DERIVATIVE,original_upstream_source="Reuters",
             origin_cluster_id="wire",duplicate_relationship=DuplicateRelationship.COMMON_ORIGIN)
        b=ps(2,url="https://y.com/a",source_layer=SourceLayer.DERIVATIVE,original_upstream_source="Reuters",
             origin_cluster_id="wire",duplicate_relationship=DuplicateRelationship.COMMON_ORIGIN)
        c=EvidenceConstructor().construct(request=req(),processed_sources=[a,b]).evidence_cards[0]
        self.assertTrue(c["deduplication"]["derivative_or_repeated_reporting"])
        self.assertNotEqual(c["evidence_dimensions"]["independence"]["assessment"],"independent")
        self.valid(c)

    def test_independent_corroboration(self):
        c=EvidenceConstructor().construct(request=req(),processed_sources=[
            ps(1,source_layer=SourceLayer.PRIMARY,source_family="official / primary"),ps(2)
        ]).evidence_cards[0]
        self.assertEqual(c["deduplication"]["duplicate_relationship"],"independent_bundle")
        self.assertEqual(c["evidence_dimensions"]["corroboration"]["assessment"],"independently_corroborated")
        self.valid(c)

    def test_credible_contradiction(self):
        a=ps(1,source_layer=SourceLayer.PRIMARY,source_family="official / primary",
             contradiction_group_id="g",contradiction_polarity="yes")
        b=ps(2,source_layer=SourceLayer.PRIMARY,source_family="official / primary",
             normalized_claim="Implementation has not begun.",snippet="Implementation has not begun.",
             contradiction_group_id="g",contradiction_polarity="no")
        out=EvidenceConstructor().construct(request=req(),processed_sources=[a,b])
        self.assertEqual(len(out.evidence_cards),2)
        for c in out.evidence_cards:
            self.assertEqual(c["consistency_state"]["state"],"contradicts")
            self.valid(c)

    def test_current_vs_historical(self):
        current=EvidenceConstructor().construct(request=req(),processed_sources=[ps(1)]).evidence_cards[0]
        historical=EvidenceConstructor().construct(
            request=req(request_type=SimpleNamespace(value="strict_cutoff_backtest")),
            processed_sources=[ps(2)]).evidence_cards[0]
        self.assertEqual(current["temporal_role"],"current_case")
        self.assertEqual(historical["temporal_role"],"historical_reference")

    def test_observability_uncertainty(self):
        c=EvidenceConstructor().construct(
            request=req(),processed_sources=[ps(1,observability_flags=("non_disclosure","attribution_gap"))]
        ).evidence_cards[0]
        self.assertIn("Observed reporting frequency is not treated as true incidence",
                      c["assessment_uncertainty"]["notes"])
        self.assertEqual(c["assessment_uncertainty"]["attribution_state"],"unresolved")
        self.valid(c)

    def test_selective_dimensions_omitted_vs_unknown(self):
        out=EvidenceConstructor().construct(request=req(),processed_sources=[ps(1)])
        c=out.evidence_cards[0]
        self.assertNotIn("track_record_reliability",c["evidence_dimensions"])
        self.assertEqual(c["evidence_dimensions"]["independence"]["assessment"],"unknown")
        self.assertLess(len(c["evidence_dimensions"]),len(CANONICAL_EVIDENCE_DIMENSIONS))
        self.assertGreater(out.telemetry.dimensions_omitted["track_record_reliability"],0)
        self.valid(c)

    def test_atomicity(self):
        x=ps(1,raw_metadata={"atomic_claims":[
            {"normalized_claim":"Implementation has begun.","evidence_type":"status"},
            {"normalized_claim":"Budget was allocated.","evidence_type":"budget"}]})
        out=EvidenceConstructor().construct(request=req(),processed_sources=[x])
        self.assertEqual(len(out.evidence_cards),2)
        self.assertEqual(out.telemetry.atomicity_splits,1)
        for c in out.evidence_cards: self.valid(c)

    def test_hypothesis_relationship(self):
        x=ps(1,raw_metadata={"hypothesis_relationships":[{
            "hypothesis_id":"h1","relationship":"supports","direction":"favors_hypothesis",
            "characterization_strength":"strong","rationale":"direct observation"}]})
        c=EvidenceConstructor().construct(request=req(),processed_sources=[x]).evidence_cards[0]
        self.assertEqual(c["hypothesis_relationships"][0]["characterization_strength"],"strong")
        self.assertNotIn("probability",json.dumps(c).lower())
        self.valid(c)

    def test_provenance_lineage(self):
        c=EvidenceConstructor().construct(request=req(),processed_sources=[ps(1)]).evidence_cards[0]
        lin=c["extensions"]["room4_lineage"]
        self.assertEqual(lin["processed_source_ids"],["ps1"])
        self.assertEqual(lin["search_result_ids"],["sr1"])
        self.assertEqual(lin["research_request_id"],"rr1")
        self.valid(c)

    def test_no_probability_update(self):
        c=EvidenceConstructor().construct(request=req(),processed_sources=[ps(1)]).evidence_cards[0]
        s=json.dumps(c).lower()
        self.assertNotIn("probability_update",s)
        self.assertNotIn("probability_delta",s)
        self.assertNotIn("forecast_output",s)

if __name__=="__main__": unittest.main()
