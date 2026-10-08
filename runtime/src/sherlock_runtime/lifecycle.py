from __future__ import annotations
from dataclasses import dataclass,field
from datetime import datetime,timezone
from enum import Enum
from typing import Any,Mapping
from uuid import uuid4

class RunStatus(str,Enum):
 CREATED="created"; RESOLUTION_CHECKED="resolution_checked"; ROUTED="routed"; PRIOR_ESTABLISHED="prior_established"; RESEARCHING="researching"; EVIDENCE_READY="evidence_ready"; FORECASTING="forecasting"; SYNTHESIZING="synthesizing"; QA="qa"; COMPLETED="completed"; RETRYABLE_FAILURE="retryable_failure"; BLOCKED="blocked"; FAILED="failed"
class ReforecastMode(str,Enum):
 NO_MATERIAL_UPDATE="no_material_update"; LIGHT_REFORECAST="light_reforecast"; DEEP_REFORECAST="deep_reforecast"
class LifecycleError(RuntimeError): pass

ALLOWED_TRANSITIONS={
 RunStatus.CREATED:{RunStatus.RESOLUTION_CHECKED,RunStatus.BLOCKED,RunStatus.FAILED},
 RunStatus.RESOLUTION_CHECKED:{RunStatus.ROUTED,RunStatus.BLOCKED,RunStatus.FAILED},
 RunStatus.ROUTED:{RunStatus.PRIOR_ESTABLISHED,RunStatus.BLOCKED,RunStatus.FAILED},
 RunStatus.PRIOR_ESTABLISHED:{RunStatus.RESEARCHING,RunStatus.FORECASTING,RunStatus.BLOCKED,RunStatus.FAILED},
 RunStatus.RESEARCHING:{RunStatus.EVIDENCE_READY,RunStatus.RETRYABLE_FAILURE,RunStatus.BLOCKED,RunStatus.FAILED},
 RunStatus.EVIDENCE_READY:{RunStatus.FORECASTING,RunStatus.BLOCKED,RunStatus.FAILED},
 RunStatus.FORECASTING:{RunStatus.SYNTHESIZING,RunStatus.RETRYABLE_FAILURE,RunStatus.BLOCKED,RunStatus.FAILED},
 RunStatus.SYNTHESIZING:{RunStatus.QA,RunStatus.RETRYABLE_FAILURE,RunStatus.BLOCKED,RunStatus.FAILED},
 RunStatus.QA:{RunStatus.COMPLETED,RunStatus.RETRYABLE_FAILURE,RunStatus.BLOCKED,RunStatus.FAILED},
 RunStatus.RETRYABLE_FAILURE:{RunStatus.RESEARCHING,RunStatus.FORECASTING,RunStatus.SYNTHESIZING,RunStatus.QA,RunStatus.BLOCKED,RunStatus.FAILED},
 RunStatus.BLOCKED:set(),RunStatus.FAILED:set(),RunStatus.COMPLETED:set(),
}

@dataclass(frozen=True,slots=True)
class TransitionEvent:
 transition_id:str; run_id:str; prior_state:RunStatus; next_state:RunStatus; transition_reason:str; trigger:str; retry_count:int; timestamp:datetime; parent_run_id:str|None; metadata:Mapping[str,Any]=field(default_factory=dict)

@dataclass(slots=True)
class ForecastRunLifecycle:
 run_id:str
 question_id:str
 system_version:str
 runtime_version:str
 human_mode:str
 parent_run_id:str|None=None
 experiment_id:str|None=None
 treatment_arm:str|None=None
 status:RunStatus=RunStatus.CREATED
 created_at:datetime=field(default_factory=lambda:datetime.now(timezone.utc))
 completed_at:datetime|None=None
 active_output_id:str|None=None
 output_history:list[str]=field(default_factory=list)
 retry_count:int=0
 retry_ceiling:int=2
 transitions:list[TransitionEvent]=field(default_factory=list)
 reforecast_mode:ReforecastMode|None=None
 reforecast_trigger:str|None=None
 def transition(self,next_state,*,reason,trigger,metadata=None):
  if next_state not in ALLOWED_TRANSITIONS[self.status]: raise LifecycleError(f"invalid transition: {self.status.value} -> {next_state.value}")
  prior=self.status; self.status=next_state
  if next_state is RunStatus.COMPLETED:self.completed_at=datetime.now(timezone.utc)
  self.transitions.append(TransitionEvent(f"trans_{uuid4().hex}",self.run_id,prior,next_state,reason,trigger,self.retry_count,datetime.now(timezone.utc),self.parent_run_id,dict(metadata or {})))
 def mark_retryable_failure(self,*,reason,trigger): self.transition(RunStatus.RETRYABLE_FAILURE,reason=reason,trigger=trigger)
 def retry_to(self,target_state,*,reason,trigger):
  if self.status is not RunStatus.RETRYABLE_FAILURE: raise LifecycleError("retry requires RETRYABLE_FAILURE state")
  if self.retry_count>=self.retry_ceiling: raise LifecycleError("retry ceiling reached; fallback/block/fail required")
  self.retry_count+=1; self.transition(target_state,reason=reason,trigger=trigger)
 def exhaust_retry_to(self,terminal_state,*,reason,trigger):
  if self.status is not RunStatus.RETRYABLE_FAILURE: raise LifecycleError("retry exhaustion requires RETRYABLE_FAILURE state")
  if terminal_state not in {RunStatus.BLOCKED,RunStatus.FAILED}: raise LifecycleError("retry exhaustion must block or fail explicitly")
  self.transition(terminal_state,reason=reason,trigger=trigger)
 def set_active_output(self,output_id):
  if not output_id.strip(): raise ValueError("output_id required")
  if self.active_output_id is not None and self.active_output_id not in self.output_history:self.output_history.append(self.active_output_id)
  self.active_output_id=output_id
 def create_reforecast(self,*,mode,trigger,child_run_id=None):
  if not trigger.strip(): raise ValueError("reforecast trigger required")
  return ForecastRunLifecycle(child_run_id or f"fr_{uuid4().hex}",self.question_id,self.system_version,self.runtime_version,self.human_mode,parent_run_id=self.run_id,experiment_id=self.experiment_id,treatment_arm=self.treatment_arm,retry_ceiling=self.retry_ceiling,reforecast_mode=mode,reforecast_trigger=trigger)
 def record_no_material_update(self,*,trigger):
  child=self.create_reforecast(mode=ReforecastMode.NO_MATERIAL_UPDATE,trigger=trigger); child.status=RunStatus.COMPLETED; child.completed_at=datetime.now(timezone.utc); child.active_output_id=self.active_output_id; child.output_history=list(self.output_history)
  if self.active_output_id: child.output_history.append(self.active_output_id)
  return child
