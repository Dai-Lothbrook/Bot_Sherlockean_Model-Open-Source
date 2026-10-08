from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Mapping, Sequence
from .runtime_types import DecisionClass, ForecasterOutput, ForecasterRole, PriorState, PublicCommentMode, RuntimeArtifactLedger, RuntimeEvent, RuntimeMetadata

RUNTIME_STAGE_ORDER=("resolution_audit","typing_profile_depth","open_forecast_run","outside_view_prior","causal_or_statistical_model","information_engine_if_needed","probability_updates","two_forecaster_outputs","disagreement_reconciliation","probability_synthesis","qa","forecast_output","public_comment","signpost_monitoring")

class RuntimeInvariantError(RuntimeError): pass

@dataclass(frozen=True, slots=True)
class RuntimeArchitecture:
    version: str="runtime_architecture_v0.1"
    stage_order: tuple[str,...]=RUNTIME_STAGE_ORDER
    disagreement_threshold: float=0.12
    def validate_prior_before_current_evidence(self,ledger):
        if ledger.prior is None: raise RuntimeInvariantError("PRIOR_BEFORE_CURRENT_EVIDENCE: current-case evidence cannot be incorporated before p0")
    def establish_prior(self,ledger,prior):
        prior.validate(); ledger.prior=prior
    def record_current_evidence(self,ledger,evidence_card_ids:Sequence[str]):
        self.validate_prior_before_current_evidence(ledger); ledger.evidence_card_ids.extend(str(x) for x in evidence_card_ids)
    def delta_from_prior(self,*,prior,posterior):
        if not 0<=posterior<=1: raise ValueError("posterior must be in [0, 1]")
        return posterior-prior.probability
    def validate_two_forecasters(self,a,b):
        a.validate(); b.validate()
        if a.role is not ForecasterRole.OUTSIDE_VIEW_CONSTRAINT: raise RuntimeInvariantError("Forecaster A must own outside-view/constraint role")
        if b.role is not ForecasterRole.MECHANISM_CHANGE: raise RuntimeInvariantError("Forecaster B must own mechanism/change role")
    def disagreement(self,a,b):
        self.validate_two_forecasters(a,b); return abs(a.probability-b.probability)
    def requires_reconciliation(self,a,b): return self.disagreement(a,b)>=self.disagreement_threshold
    def choose_public_comment_mode(self,*,material_ambiguity=False,large_disagreement=False,structural_break=False,high_value=False,small_update=False,simple_case=False):
        if material_ambiguity or large_disagreement or structural_break or high_value: return PublicCommentMode.EXTENDED
        if small_update and simple_case: return PublicCommentMode.CONCISE
        return PublicCommentMode.STANDARD
    def standard_public_comment_sections(self): return ("Forecast","Outside View","Why I Moved From the Prior","Key Uncertainty","What Would Change My Mind")
    def observability_contract(self,metadata,ledger):
        return {"run_id":metadata.run_id,"parent_run_id":metadata.parent_run_id,"system_version":metadata.system_version,"runtime_version":metadata.runtime_version,"prompt_versions":dict(metadata.prompt_versions),"model_configuration":dict(metadata.model_configuration),"profile_version":metadata.profile_version,"routing_policy_version":metadata.routing_policy_version,"retrieval_policy_version":metadata.retrieval_policy_version,"forecaster_configuration":dict(metadata.forecaster_configuration),"aggregation_method":metadata.aggregation_method,"human_mode":metadata.human_mode.value,"experiment_id":metadata.experiment_id,"treatment_arm":metadata.treatment_arm,"artifacts":{"prior":ledger.prior,"forecaster_a":ledger.forecaster_a,"forecaster_b":ledger.forecaster_b,"disagreement":ledger.disagreement,"evidence_card_ids":tuple(ledger.evidence_card_ids),"probability_update_ids":tuple(ledger.probability_update_ids),"aggregation":ledger.aggregation,"human_intervention_ids":tuple(ledger.human_intervention_ids),"qa":ledger.qa,"forecast_output_id":ledger.forecast_output_id,"public_comment":ledger.public_comment}}

@dataclass(slots=True)
class RuntimeSkeleton:
    metadata: RuntimeMetadata
    architecture: RuntimeArchitecture=field(default_factory=RuntimeArchitecture)
    ledger: RuntimeArtifactLedger=field(default_factory=RuntimeArtifactLedger)
    events: list[RuntimeEvent]=field(default_factory=list)
    def emit(self,event_type,*,decision_class=None,metadata=None):
        self.events.append(RuntimeEvent.create(run_id=self.metadata.run_id,event_type=event_type,decision_class=decision_class,metadata=metadata))
    def establish_prior(self,prior):
        self.architecture.establish_prior(self.ledger,prior)
        self.emit("prior_established",decision_class=DecisionClass.HARD_RULE,metadata={"p0":prior.probability,"plausible_range":[prior.plausible_low,prior.plausible_high],"no_defensible_reference_class":prior.no_defensible_reference_class})
    def add_current_evidence(self,evidence_card_ids):
        self.architecture.record_current_evidence(self.ledger,evidence_card_ids)
        self.emit("current_evidence_recorded",decision_class=DecisionClass.HARD_RULE,metadata={"evidence_card_ids":list(evidence_card_ids)})
    def set_forecasters(self,a,b):
        self.architecture.validate_two_forecasters(a,b); self.ledger.forecaster_a=a; self.ledger.forecaster_b=b
        gap=self.architecture.disagreement(a,b); self.ledger.disagreement={"absolute_probability_gap":gap,"requires_reconciliation":gap>=self.architecture.disagreement_threshold}
        self.emit("two_forecaster_state_ready",decision_class=DecisionClass.POLICY_GUIDED,metadata=dict(self.ledger.disagreement))
