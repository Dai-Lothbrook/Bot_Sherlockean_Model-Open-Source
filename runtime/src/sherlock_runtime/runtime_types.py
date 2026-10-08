from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Mapping
from uuid import uuid4

class DecisionClass(str, Enum):
    HARD_RULE="hard_rule"; POLICY_GUIDED="policy_guided"; OPEN_JUDGMENT="open_judgment"
class HumanMode(str, Enum):
    AUTONOMOUS="autonomous"; HUMAN_REVIEW="human_review"; HUMAN_COLLABORATIVE="human_collaborative"
class PublicCommentMode(str, Enum):
    CONCISE="concise"; STANDARD="standard"; EXTENDED="extended"
class DepthPolicy(str, Enum):
    MINIMAL="minimal"; STANDARD="standard"; DEEP="deep"
class QuestionFormat(str, Enum):
    BINARY="binary"; NUMERIC="numeric"; MULTIPLE_CHOICE="multiple_choice"; OTHER="other"
class ForecasterRole(str, Enum):
    OUTSIDE_VIEW_CONSTRAINT="outside_view_constraint"; MECHANISM_CHANGE="mechanism_change"

@dataclass(frozen=True, slots=True)
class PriorState:
    probability: float
    plausible_low: float
    plausible_high: float
    reference_class_ids: tuple[str,...]=()
    base_rate_ids: tuple[str,...]=()
    prior_basis: str="outside_view"
    transportability: str="unknown"
    main_uncertainty: str=""
    no_defensible_reference_class: bool=False
    def validate(self)->None:
        for n,v in (("probability",self.probability),("plausible_low",self.plausible_low),("plausible_high",self.plausible_high)):
            if not 0<=v<=1: raise ValueError(f"{n} must be in [0, 1]")
        if not self.plausible_low<=self.probability<=self.plausible_high: raise ValueError("prior probability must lie inside plausible range")
        if self.no_defensible_reference_class and self.base_rate_ids: raise ValueError("NO_DEFENSIBLE_REFERENCE_CLASS cannot carry fabricated BaseRate references")

@dataclass(frozen=True, slots=True)
class ForecasterOutput:
    role: ForecasterRole
    probability: float
    plausible_low: float
    plausible_high: float
    rationale: str
    evidence_card_ids: tuple[str,...]=()
    hypothesis_ids: tuple[str,...]=()
    def validate(self)->None:
        if not 0<=self.probability<=1: raise ValueError("forecaster probability must be in [0, 1]")
        if not 0<=self.plausible_low<=self.probability<=self.plausible_high<=1: raise ValueError("invalid forecaster plausible range")
        if not self.rationale.strip(): raise ValueError("forecaster rationale is required")

@dataclass(frozen=True, slots=True)
class RuntimeMetadata:
    run_id: str
    system_version: str
    runtime_version: str
    prompt_versions: Mapping[str,str]=field(default_factory=dict)
    model_configuration: Mapping[str,str]=field(default_factory=dict)
    profile_version: str|None=None
    routing_policy_version: str|None=None
    retrieval_policy_version: str|None=None
    forecaster_configuration: Mapping[str,str]=field(default_factory=dict)
    aggregation_method: str="configurable"
    human_mode: HumanMode=HumanMode.AUTONOMOUS
    experiment_id: str|None=None
    treatment_arm: str|None=None
    parent_run_id: str|None=None

@dataclass(slots=True)
class RuntimeArtifactLedger:
    prior: PriorState|None=None
    forecaster_a: ForecasterOutput|None=None
    forecaster_b: ForecasterOutput|None=None
    disagreement: Mapping[str,Any]|None=None
    evidence_card_ids: list[str]=field(default_factory=list)
    probability_update_ids: list[str]=field(default_factory=list)
    aggregation: Mapping[str,Any]|None=None
    human_intervention_ids: list[str]=field(default_factory=list)
    qa: Mapping[str,Any]|None=None
    forecast_output_id: str|None=None
    public_comment: str|None=None
    def current_evidence_allowed(self)->bool: return self.prior is not None

@dataclass(frozen=True, slots=True)
class RuntimeEvent:
    event_id: str
    run_id: str
    event_type: str
    created_at: datetime
    decision_class: DecisionClass|None=None
    metadata: Mapping[str,Any]=field(default_factory=dict)
    @classmethod
    def create(cls,*,run_id,event_type,decision_class=None,metadata=None):
        return cls(f"evt_{uuid4().hex}",run_id,event_type,datetime.now(timezone.utc),decision_class,dict(metadata or {}))
