from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
from typing import Any, Mapping, Sequence
from .research_request import SignalClass
from .source_processing import DiscriminatingRelation, DuplicateRelationship, ProcessedSource, RelevanceLevel, SourceLayer

CANONICAL_EVIDENCE_DIMENSIONS=("access","directness","track_record_reliability","independence","corroboration","specificity","temporal_relevance","manipulation_risk","mechanism_proximity","diagnosticity")
_DIMENSION_ASSESSMENT_ENUMS={
"access":{"direct_access","close","intermediate","remote","unknown"},
"directness":{"direct","mediated","inferred","summarized","derivative","mixed","unknown"},
"track_record_reliability":{"high","moderate","low","mixed","unknown"},
"independence":{"independent","partially_independent","dependent","common_origin","unknown"},
"corroboration":{"independently_corroborated","partially_corroborated","uncorroborated","contradicted","unknown"},
"specificity":{"high","moderate","low","unknown"},
"temporal_relevance":{"high","moderate","low","stale","unknown"},
"manipulation_risk":{"low","moderate","high","unknown"},
"mechanism_proximity":{"direct_pathway","near_pathway","indirect","remote","unknown"},
"diagnosticity":{"high","moderate","low","non_diagnostic","uncertain"},}
_HR={"supports","weakens","contradicts","unaffected","mixed","uncertain"}; _HD={"favors_hypothesis","against_hypothesis","no_material_direction","ambiguous"}; _HS={"noise","weak","moderate","strong","exceptional"}
class EvidenceConstructionError(ValueError): pass

@dataclass(frozen=True,slots=True)
class EvidenceConstructionTelemetry:
    processed_sources_received:int; source_groups_considered:int; cards_created:int; cards_rejected:int; atomicity_splits:int; dimensions_assessed:Mapping[str,int]; dimensions_omitted:Mapping[str,int]; hypothesis_relationship_count:int; contradiction_card_count:int; errors:tuple[str,...]=()

@dataclass(frozen=True,slots=True)
class EvidenceConstructionOutcome:
    evidence_cards:tuple[dict[str,Any],...]; rejected_processed_source_ids:tuple[str,...]; telemetry:EvidenceConstructionTelemetry

@dataclass(frozen=True,slots=True)
class EvidenceConstructionConfig:
    minimum_relevance:tuple[RelevanceLevel,...]=(RelevanceLevel.HIGH,RelevanceLevel.MEDIUM,RelevanceLevel.LOW)

class EvidenceConstructor:
    """Room 4D: ProcessedSource -> canonical Room 2 EvidenceCard dictionaries."""
    def __init__(self,config=None): self.config=config or EvidenceConstructionConfig()

    def construct(self,*,request,processed_sources:Sequence[ProcessedSource],created_at:datetime|None=None):
        now=created_at or datetime.now(timezone.utc)
        if now.tzinfo is None or now.utcoffset() is None: raise EvidenceConstructionError("created_at must be timezone-aware")
        q=_req(getattr(request,"question_id",None),"question_id"); fr=_req(getattr(request,"forecast_run_id",None),"forecast_run_id")
        survived=[s for s in processed_sources if s.survived and s.relevance in self.config.minimum_relevance]
        rejected=[s.processed_source_id for s in processed_sources if s not in survived]
        units=[]; splits=0; errors=[]
        for s in survived:
            claims=_atomic_claims(s); splits+=max(0,len(claims)-1)
            for i,c in enumerate(claims): units.append((s,c,i,len(claims)))
        groups={}
        for unit in units:
            s,c,_,_=unit
            key=(_key(str(c["normalized_claim"])),s.contradiction_group_id,s.contradiction_polarity)
            groups.setdefault(key,[]).append(unit)
        cards=[]
        for (claim_key,contradiction_group,polarity),us in groups.items():
            try: cards.append(self._build(request,q,fr,now,claim_key,contradiction_group,polarity,us))
            except Exception as e:
                errors.append(f"{claim_key}: {type(e).__name__}: {e}"); rejected.extend(s.processed_source_id for s,_,_,_ in us)
        _link_contradictions(cards); _link_related(cards)
        assessed={n:0 for n in CANONICAL_EVIDENCE_DIMENSIONS}; hcount=0; ccount=0
        for card in cards:
            for n in card["evidence_dimensions"]: assessed[n]+=1
            hcount+=len(card.get("hypothesis_relationships",[]))
            if card.get("consistency_state",{}).get("state") in {"contradicts","partially_contradicts","unresolved"}: ccount+=1
        omitted={n:len(cards)-assessed[n] for n in CANONICAL_EVIDENCE_DIMENSIONS}
        tel=EvidenceConstructionTelemetry(len(processed_sources),len(groups),len(cards),len(set(rejected)),splits,assessed,omitted,hcount,ccount,tuple(errors))
        return EvidenceConstructionOutcome(tuple(cards),tuple(dict.fromkeys(rejected)),tel)

    def _build(self,request,q,fr,now,claim_key,contradiction_group,polarity,units):
        sources=[u[0] for u in units]; rep=_representative(sources); claim=units[0][1]; origins=tuple(dict.fromkeys(s.origin_cluster_id for s in sources)); indep=len(origins)
        cid="ev_"+sha256(f"{q}\n{fr}\n{claim_key}\n{polarity or ''}\n{'|'.join(origins)}".encode()).hexdigest()[:24]
        prov={"source_name":rep.source_name or rep.provider,"source_type":rep.source_family or "unknown","source_layer":rep.source_layer.value}
        if rep.url: prov["source_url"]=rep.url
        if rep.raw_metadata_reference: prov["source_reference"]=rep.raw_metadata_reference
        if rep.original_upstream_source: prov["original_underlying_source"]={"name":rep.original_upstream_source}
        if rep.language: prov["language"]=rep.language
        if rep.geography: prov["geography"]=rep.geography
        temporal={"retrieved_at":rep.retrieval_time.isoformat()}
        if rep.event_time: temporal["underlying_event_at"]=rep.event_time.isoformat()
        if rep.publication_time: temporal["published_at"]=rep.publication_time.isoformat()
        card={"schema_version":"0.1","object_version":1,"evidence_card_id":cid,"question_id":q,"forecast_run_id":fr,"created_at":now.isoformat(),"temporal_role":_temporal_role(request),"claim":{"normalized_claim":str(claim["normalized_claim"]).strip(),"evidence_type":str(claim.get("evidence_type") or rep.source_family or "reported_observation")},"temporal":temporal,"source_provenance":prov,"deduplication":{"source_family":rep.source_family or "unknown","independence_cluster_id":origins[0] if indep==1 else "bundle_"+sha256("|".join(origins).encode()).hexdigest()[:20],"derivative_or_repeated_reporting":any(_derivative(s) for s in sources),"duplicate_relationship":_dup(rep,indep),"notes":_dedup_notes(sources,indep)},"evidence_dimensions":_dimensions(request,sources,indep),"assessment_uncertainty":_uncertainty(sources),"extensions":{"room4_lineage":{"research_request_id":str(getattr(request,"request_id","unknown_request")),"processed_source_ids":[s.processed_source_id for s in sources],"search_result_ids":[s.search_result_id for s in sources],"providers":list(dict.fromkeys(s.provider for s in sources)),"origin_cluster_ids":list(origins),"contradiction_group_id":contradiction_group,"contradiction_polarity":polarity},"signal_function":getattr(getattr(request,"signal_class",SignalClass.UNKNOWN),"value","unknown"),"observability_flags":list(dict.fromkeys(f for s in sources for f in s.observability_flags)),"atomicity":{"source_claim_count":max(u[3] for u in units),"split_from_multi_claim_source":any(u[3]>1 for u in units)}}}
        if claim.get("summary_or_excerpt"): card["claim"]["summary_or_excerpt"]=str(claim["summary_or_excerpt"])[:2000]
        rels=_relationships(sources,claim)
        if rels: card["hypothesis_relationships"]=rels
        if contradiction_group: card["consistency_state"]={"state":"unresolved","notes":f"Room 4C preserved contradiction group {contradiction_group}; no consensus manufactured."}
        return card

def _atomic_claims(s):
    ex=(s.raw_metadata or {}).get("atomic_claims"); out=[]
    if isinstance(ex,Sequence) and not isinstance(ex,(str,bytes)):
        for x in ex:
            if isinstance(x,str) and x.strip(): out.append({"normalized_claim":x.strip()})
            elif isinstance(x,Mapping) and isinstance(x.get("normalized_claim"),str) and x["normalized_claim"].strip(): out.append(dict(x))
    if out: return out
    c=(s.normalized_claim or s.snippet or s.title or "").strip()
    if not c: raise EvidenceConstructionError(f"{s.processed_source_id} has no coherent claim")
    return [{"normalized_claim":c}]

def _representative(ss):
    rank={SourceLayer.PRIMARY:0,SourceLayer.MIXED:1,SourceLayer.SECONDARY:2,SourceLayer.UNKNOWN:3,SourceLayer.DERIVATIVE:4}
    return sorted(ss,key=lambda s:(rank.get(s.source_layer,9),0 if s.publication_time else 1,s.processed_source_id))[0]

def _dimensions(request,ss,indep):
    rep=_representative(ss); d={}
    if rep.source_layer is SourceLayer.PRIMARY: d["access"]=_dim("direct_access","Primary/official source has direct institutional or data access.","moderate")
    elif rep.source_layer is SourceLayer.SECONDARY: d["access"]=_dim("intermediate","Secondary source mediates access.","moderate")
    elif rep.source_layer is SourceLayer.DERIVATIVE: d["access"]=_dim("remote","Derivative source is removed from underlying information.","moderate")
    d["directness"]=_dim({SourceLayer.PRIMARY:"direct",SourceLayer.SECONDARY:"mediated",SourceLayer.DERIVATIVE:"derivative",SourceLayer.MIXED:"mixed",SourceLayer.UNKNOWN:"unknown"}[rep.source_layer],"From Room 4C source layer.","moderate")
    rv=_explicit(ss,"track_record_reliability",_DIMENSION_ASSESSMENT_ENUMS["track_record_reliability"])
    if rv: d["track_record_reliability"]=_dim(rv,"Explicit source/runtime metadata.","moderate")
    if indep>1: d["independence"]=_dim("independent",f"{indep} distinct origin clusters.","high")
    elif any(s.duplicate_relationship is DuplicateRelationship.COMMON_ORIGIN for s in ss): d["independence"]=_dim("common_origin","Room 4C identified a shared upstream origin.","high")
    elif any(_derivative(s) for s in ss): d["independence"]=_dim("dependent","Derivative/repeated reporting within one origin.","moderate")
    else: d["independence"]=_dim("unknown","Only one origin represented; independence unresolved.","uncertain")
    if any(s.contradiction_group_id for s in ss): d["corroboration"]=_dim("contradicted","Credible contradiction preserved by Room 4C.","high")
    elif indep>=2: d["corroboration"]=_dim("independently_corroborated",f"{indep} independent origin clusters.","high")
    elif len(ss)>1: d["corroboration"]=_dim("partially_corroborated","Multiple reports without distinct origins.","moderate")
    else: d["corroboration"]=_dim("uncorroborated","One source/origin.","moderate")
    text=next((s.normalized_claim for s in ss if s.normalized_claim),""); n=len(text.split()); d["specificity"]=_dim("high" if n>=8 else "moderate" if n>=4 else "low","Based on claim concreteness/detail.","moderate")
    role=_temporal_role(request); d["temporal_relevance"]=_dim("high" if role in {"current_case","historical_reference"} else "moderate","Valid for request temporal role.","moderate")
    flags={f for s in ss for f in s.observability_flags}
    if flags & {"strategic_deception","selective_disclosure"}: d["manipulation_risk"]=_dim("high","Explicit deception/selective-disclosure risk.","moderate")
    elif flags & {"reporting_bias","institutional_opacity","non_disclosure"}: d["manipulation_risk"]=_dim("unknown","Opacity/reporting incentives identified; manipulation unresolved.","uncertain")
    rels={s.discriminating_relation for s in ss}
    if DiscriminatingRelation.DIRECT in rels: d["mechanism_proximity"]=_dim("direct_pathway","Direct relation to discriminating observation.","moderate")
    elif DiscriminatingRelation.PARTIAL in rels: d["mechanism_proximity"]=_dim("near_pathway","Partial relation to discriminating observation.","moderate")
    elif rels=={DiscriminatingRelation.NONE}: d["mechanism_proximity"]=_dim("indirect","No direct relation to discriminating observation.","moderate")
    metas=[r for s in ss for r in _rawrels(s)]
    if metas:
        strengths=[str(r.get("characterization_strength","")).lower() for r in metas]; diag="high" if any(x in {"strong","exceptional"} for x in strengths) else "moderate" if "moderate" in strengths else "low" if any(x in {"weak","noise"} for x in strengths) else "uncertain"; d["diagnosticity"]=_dim(diag,"Explicit hypothesis-relative relationship metadata.","moderate")
    elif DiscriminatingRelation.DIRECT in rels: d["diagnosticity"]=_dim("moderate","Direct bearing on discriminating observation.","moderate")
    elif DiscriminatingRelation.NONE in rels: d["diagnosticity"]=_dim("non_diagnostic","No direct discriminating relation.","moderate")
    for k,v in d.items():
        if v["assessment"] not in _DIMENSION_ASSESSMENT_ENUMS[k]: raise EvidenceConstructionError(f"invalid {k}")
    return d

def _relationships(ss,claim):
    out=[]
    for s in ss:
        for r in _rawrels(s):
            n=_normrel(r)
            if n and n not in out: out.append(n)
    ex=claim.get("hypothesis_relationships")
    if isinstance(ex,Sequence) and not isinstance(ex,(str,bytes)):
        for r in ex:
            if isinstance(r,Mapping):
                n=_normrel(r)
                if n and n not in out: out.append(n)
    return out

def _rawrels(s):
    v=(s.raw_metadata or {}).get("hypothesis_relationships")
    return [x for x in v if isinstance(x,Mapping)] if isinstance(v,Sequence) and not isinstance(v,(str,bytes)) else []

def _normrel(r):
    hid=str(r.get("hypothesis_id") or "").strip()
    if not hid: return None
    rel=str(r.get("relationship") or "").lower(); direction=str(r.get("direction") or "").lower(); strength=str(r.get("characterization_strength") or "").lower()
    o={"hypothesis_id":hid,"relationship":rel if rel in _HR else "uncertain","direction":direction if direction in _HD else "ambiguous","characterization_strength":strength if strength in _HS else "weak"}
    if isinstance(r.get("rationale"),str) and r["rationale"].strip(): o["rationale"]=r["rationale"].strip()
    return o

def _uncertainty(ss):
    flags={f for s in ss for f in s.observability_flags}; miss=[]
    if any(s.publication_time is None for s in ss): miss.append("publication_time")
    if any(s.event_time is None for s in ss): miss.append("event_time")
    if flags & {"undercovered","selective_disclosure","institutional_opacity","non_disclosure"}: miss.append("complete_observation_of_underlying_incidence")
    if flags & {"attribution_gap","incomplete_verification"}: miss.append("attribution_or_verification")
    source="high" if all(s.source_layer is SourceLayer.PRIMARY for s in ss) else "low" if any(s.source_layer in {SourceLayer.UNKNOWN,SourceLayer.DERIVATIVE} for s in ss) else "moderate"
    interp="uncertain" if flags & {"selective_disclosure","institutional_opacity","reporting_bias"} else "low" if any(s.relevance is RelevanceLevel.LOW for s in ss) else "moderate"
    attr="unresolved" if flags & {"attribution_gap","incomplete_verification"} else "partially_resolved" if any(s.original_upstream_source for s in ss) else "not_applicable"
    o={"source_assessment_confidence":source,"interpretation_confidence":interp,"attribution_state":attr}
    if miss: o["missing_information"]=list(dict.fromkeys(miss))
    if flags: o["notes"]="Observability/coverage flags preserved from Room 4C: "+", ".join(sorted(flags))+". Observed reporting frequency is not treated as true incidence."
    return o

def _link_contradictions(cards):
    gs={}
    for c in cards:
        lin=c["extensions"]["room4_lineage"]; g=lin.get("contradiction_group_id")
        if g: gs.setdefault(g,[]).append(c)
    for group in gs.values():
        pol={c["extensions"]["room4_lineage"].get("contradiction_polarity") for c in group}; pol.discard(None)
        if len(pol)>1:
            ids=[c["evidence_card_id"] for c in group]
            for c in group: c["consistency_state"]={"state":"contradicts","conflicting_evidence_card_ids":[x for x in ids if x!=c["evidence_card_id"]],"notes":"Credible contradiction preserved from Room 4C; no consensus manufactured."}

def _link_related(cards):
    gs={}
    for c in cards: gs.setdefault(c["deduplication"]["independence_cluster_id"],[]).append(c)
    for group in gs.values():
        if len(group)>1:
            ids=[c["evidence_card_id"] for c in group]
            for c in group: c["deduplication"]["related_evidence_card_ids"]=[x for x in ids if x!=c["evidence_card_id"]]

def _dup(s,indep):
    if indep>1:return "independent_bundle"
    return {DuplicateRelationship.ORIGINAL:"original",DuplicateRelationship.INDEPENDENT:"independent_bundle",DuplicateRelationship.COMMON_ORIGIN:"common_origin",DuplicateRelationship.SYNDICATED:"syndicated",DuplicateRelationship.NEAR_DUPLICATE:"partial_duplicate",DuplicateRelationship.EXACT_DUPLICATE:"suspected_duplicate",DuplicateRelationship.SUSPECTED_DERIVATIVE:"suspected_duplicate",DuplicateRelationship.UNKNOWN:"unknown"}.get(s.duplicate_relationship,"unknown")

def _derivative(s): return s.source_layer is SourceLayer.DERIVATIVE or s.duplicate_relationship in {DuplicateRelationship.COMMON_ORIGIN,DuplicateRelationship.SYNDICATED,DuplicateRelationship.SUSPECTED_DERIVATIVE}

def _temporal_role(request):
    rt=getattr(getattr(request,"request_type",None),"value",str(getattr(request,"request_type","")))
    if rt in {"historical_reference_class","strict_cutoff_backtest"}: return "historical_reference"
    if rt in {"current_evidence","monitoring_signpost","resolver_lookup","rival_falsification"}: return "current_case"
    return "unknown"

def _dedup_notes(ss,indep):
    if indep>1:return f"Atomic claim consolidated across {indep} distinct Room 4C origin clusters."
    if any(_derivative(s) for s in ss):return "Room 4C identified derivative/common-origin reporting; source count is not evidence independence."
    return "Single Room 4C origin cluster."

def _dim(a,r,c): return {"assessment":a,"rationale":r,"confidence":c}
def _explicit(ss,key,allowed):
    vals=[str((s.raw_metadata or {}).get(key)).lower() for s in ss if isinstance((s.raw_metadata or {}).get(key),str) and str((s.raw_metadata or {}).get(key)).lower() in allowed]
    return vals[0] if vals and len(set(vals))==1 else "mixed" if vals and "mixed" in allowed else None
def _key(t): return " ".join(t.lower().split())
def _req(v,n):
    if not isinstance(v,str) or not v.strip(): raise EvidenceConstructionError(f"{n} is required")
    return v.strip()
