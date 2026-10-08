from __future__ import annotations
from dataclasses import dataclass,field
from enum import Enum
from typing import Any,Callable,Mapping,Sequence
from uuid import uuid4
from .runtime_types import DecisionClass,DepthPolicy,HumanMode,QuestionFormat

class RoutingError(RuntimeError): pass
class RuntimeAction(str,Enum):
 RESOLUTION_AUDIT="resolution_audit"; ROUTE_FORMAT_PROFILE_DEPTH="route_format_profile_depth"; ESTABLISH_PRIOR="establish_prior"; BUILD_CAUSAL_OR_STATISTICAL_MODEL="build_causal_or_statistical_model"; CALL_ROOM4="call_room4_information_engine"; FORECASTERS="run_two_forecasters"; RECONCILE="reconcile_disagreement"; SYNTHESIZE="probability_synthesis"; QA="qa"; OUTPUT="forecast_output"; HUMAN_GATE="human_gate"; BLOCK="block"
class DisagreementCategory(str,Enum):
 RESOLUTION_INTERPRETATION="resolution_interpretation"; REFERENCE_CLASS="reference_class"; EVIDENCE_SELECTION="evidence_selection"; EVIDENCE_WEIGHTING="evidence_weighting"; CAUSAL_MODEL="causal_model"; PROBABILITY_TRANSLATION="probability_translation"; UNCERTAINTY_DISTRIBUTION_SHAPE="uncertainty_distribution_shape"

@dataclass(frozen=True,slots=True)
class RoutingInput:
 question_format:QuestionFormat
 resolution_usable:bool
 resolution_ambiguity:bool=False
 domain_profile_id:str="generic"
 complexity:int=1
 domain_risk:int=1
 information_environment_risk:int=1
 strategic_importance:int=1
 current_information_needed:bool=True
 evidence_sufficient:bool=False
 unresolved_material_contradiction:bool=False
 structural_break:bool=False
 high_value:bool=False
 extreme_forecast:bool=False
 initial_human_mode:HumanMode=HumanMode.AUTONOMOUS
 prior_established:bool=False
 forecaster_a_probability:float|None=None
 forecaster_b_probability:float|None=None

@dataclass(frozen=True,slots=True)
class RoutingDecision:
 decision_id:str; chosen_route:RuntimeAction; decision_class:DecisionClass; reason_code:str; policy_version:str; input_state:Mapping[str,Any]; alternatives_considered:tuple[str,...]=(); cost_metadata:Mapping[str,Any]=field(default_factory=dict); latency_metadata:Mapping[str,Any]=field(default_factory=dict)

@dataclass(frozen=True,slots=True)
class RoutingPlan:
 depth:DepthPolicy; human_mode:HumanMode; next_action:RuntimeAction; decisions:tuple[RoutingDecision,...]; disagreement_category_required:bool=False; delegate_provider_routing_to_room4:bool=False; tool_router_mode:str="native"

class RuntimeRoutingPolicy:
 version="routing_policy_v0.1"
 def __init__(self,*,disagreement_threshold=0.12,jev_selector:Callable[[RoutingInput],str]|None=None):
  if not 0<=disagreement_threshold<=1: raise ValueError("disagreement_threshold must be in [0,1]")
  self.disagreement_threshold=disagreement_threshold; self.jev_selector=jev_selector
 def choose_depth(self,s):
  score=s.complexity+s.domain_risk+s.information_environment_risk+s.strategic_importance
  if s.resolution_ambiguity or s.structural_break or s.high_value or score>=10:return DepthPolicy.DEEP
  if score<=5 and not s.unresolved_material_contradiction:return DepthPolicy.MINIMAL
  return DepthPolicy.STANDARD
 def large_disagreement(self,s):
  return s.forecaster_a_probability is not None and s.forecaster_b_probability is not None and abs(s.forecaster_a_probability-s.forecaster_b_probability)>=self.disagreement_threshold
 def choose_human_mode(self,s):
  if s.initial_human_mode is HumanMode.HUMAN_COLLABORATIVE:return HumanMode.HUMAN_COLLABORATIVE
  if s.resolution_ambiguity or s.unresolved_material_contradiction or s.extreme_forecast or s.structural_break or s.high_value or self.large_disagreement(s): return HumanMode.HUMAN_REVIEW
  return s.initial_human_mode
 def plan(self,s,*,use_jev=False):
  d=self.choose_depth(s); h=self.choose_human_mode(s); mode=self._mode(s,use_jev)
  if not s.resolution_usable:
   x=self._decision(s,RuntimeAction.BLOCK,DecisionClass.HARD_RULE,"resolution_not_usable",("resolution_audit",)); return RoutingPlan(d,h,RuntimeAction.BLOCK,(x,),tool_router_mode=mode)
  if not s.prior_established:
   x=self._decision(s,RuntimeAction.ESTABLISH_PRIOR,DecisionClass.HARD_RULE,"prior_before_current_evidence",("reference_class_base_rate","structural_outside_view")); return RoutingPlan(d,h,RuntimeAction.ESTABLISH_PRIOR,(x,),tool_router_mode=mode)
  if s.current_information_needed and not s.evidence_sufficient:
   x=self._decision(s,RuntimeAction.CALL_ROOM4,DecisionClass.POLICY_GUIDED,"current_information_needed",("no_external_retrieval","room4_research_request")); return RoutingPlan(d,h,RuntimeAction.CALL_ROOM4,(x,),delegate_provider_routing_to_room4=True,tool_router_mode=mode)
  if self.large_disagreement(s):
   x=self._decision(s,RuntimeAction.RECONCILE,DecisionClass.POLICY_GUIDED,"material_forecaster_disagreement",tuple(v.value for v in DisagreementCategory)); return RoutingPlan(d,h,RuntimeAction.RECONCILE,(x,),True,False,mode)
  x=self._decision(s,RuntimeAction.SYNTHESIZE,DecisionClass.OPEN_JUDGMENT,"forecast_state_ready_for_synthesis",("configured_aggregation","reconciliation_if_needed")); return RoutingPlan(d,h,RuntimeAction.SYNTHESIZE,(x,),tool_router_mode=mode)
 def select_component(self,*,component_id,available_ids:Sequence[str],fallback_id=None):
  if component_id in available_ids:return component_id
  if fallback_id and fallback_id in available_ids:return fallback_id
  raise RoutingError(f"component unavailable and no usable fallback: {component_id}")
 def _mode(self,s,use_jev):
  if not use_jev or self.jev_selector is None:return "native"
  v=self.jev_selector(s)
  if v not in {"native","jev"}: raise RoutingError("JEV selector returned invalid routing mode")
  return v
 def _decision(self,s,route,cls,reason,alts):
  return RoutingDecision(f"route_{uuid4().hex}",route,cls,reason,self.version,{"question_format":s.question_format.value,"domain_profile_id":s.domain_profile_id,"resolution_usable":s.resolution_usable,"prior_established":s.prior_established,"current_information_needed":s.current_information_needed,"evidence_sufficient":s.evidence_sufficient},tuple(alts))
