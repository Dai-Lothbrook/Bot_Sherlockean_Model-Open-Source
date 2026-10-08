from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Mapping
import re, yaml

ALLOWED_STATUS={"stable","experimental","disabled"}
ENV_NAME=re.compile(r"^[A-Z][A-Z0-9_]*$")
SECRETISH=re.compile(r"(?:sk-[A-Za-z0-9._-]{12,}|tvly-[A-Za-z0-9._-]{12,}|Bearer\s+[A-Za-z0-9._-]{12,})",re.I)
class RegistryValidationError(ValueError): pass

@dataclass(frozen=True,slots=True)
class RegistryEntry:
    id:str; enabled:bool; status:str; raw:Mapping[str,Any]

class ComponentRegistry:
    def __init__(self,entries:Iterable[RegistryEntry]):
        self.entries=tuple(entries); self._by_id={e.id:e for e in self.entries}
        if len(self._by_id)!=len(self.entries): raise RegistryValidationError("registry IDs must be unique")
    def get(self,component_id,*,enabled_only=False):
        if component_id not in self._by_id: raise KeyError(f"unknown component: {component_id}")
        e=self._by_id[component_id]
        if enabled_only and not e.enabled: raise RegistryValidationError(f"component disabled: {component_id}")
        return e
    def enabled(self): return tuple(e for e in self.entries if e.enabled)

def load_yaml(path):
    d=yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    if not isinstance(d,Mapping): raise RegistryValidationError("registry YAML must contain a mapping")
    return d

def validate_model_registry(data):
    items=data.get("models")
    if not isinstance(items,list): raise RegistryValidationError("models must be a list")
    ids={str(x.get("id")) for x in items if isinstance(x,Mapping)}; out=[]
    for x in items:
        _common(x)
        for f in ("provider","exact_model_name","intended_roles","required_env_vars"):
            if f not in x: raise RegistryValidationError(f"model {x.get('id')} missing {f}")
        if x.get("fallback_model") is not None and x["fallback_model"] not in ids: raise RegistryValidationError("unknown model fallback")
        _envs(x.get("required_env_vars",[])); _nosecret(x)
        out.append(RegistryEntry(str(x["id"]),bool(x["enabled"]),str(x["status"]),dict(x)))
    return ComponentRegistry(out)

def validate_tool_registry(data):
    items=data.get("tools")
    if not isinstance(items,list): raise RegistryValidationError("tools must be a list")
    ids={str(x.get("id")) for x in items if isinstance(x,Mapping)}; out=[]
    for x in items:
        _common(x)
        for f in ("type","capabilities","intended_use","limitations","required_env_vars","experimental"):
            if f not in x: raise RegistryValidationError(f"tool {x.get('id')} missing {f}")
        if x.get("fallback") is not None and x["fallback"] not in ids: raise RegistryValidationError(f"unknown tool fallback: {x['fallback']}")
        _envs(x.get("required_env_vars",[])); _nosecret(x)
        out.append(RegistryEntry(str(x["id"]),bool(x["enabled"]),str(x["status"]),dict(x)))
    return ComponentRegistry(out)

def _common(x):
    if not isinstance(x,Mapping): raise RegistryValidationError("entry must be mapping")
    if not isinstance(x.get("id"),str) or not x["id"].strip(): raise RegistryValidationError("id required")
    if not isinstance(x.get("enabled"),bool): raise RegistryValidationError("enabled must be boolean")
    if x.get("status") not in ALLOWED_STATUS: raise RegistryValidationError("invalid status")
    if x.get("status")=="disabled" and x.get("enabled") is True: raise RegistryValidationError("disabled status cannot be enabled")
def _envs(values):
    if not isinstance(values,list): raise RegistryValidationError("required_env_vars must be list")
    for v in values:
        if not isinstance(v,str) or not ENV_NAME.fullmatch(v): raise RegistryValidationError(f"invalid env var name: {v!r}")
def _nosecret(x):
    if SECRETISH.search(repr(dict(x))): raise RegistryValidationError(f"{x.get('id')} appears to contain a secret value")
