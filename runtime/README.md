# Sherlock Room 5B — Runtime Draft

Implemented:
- 5B.1 Runtime Architecture
- 5B.2 Model & Tool Registry
- 5B.3 Routing & Orchestration Policy
- 5B.4 Forecast Run Lifecycle

Docs (in `docs/runtime/` at the repository root):
- `docs/runtime/RUNTIME_ARCHITECTURE_v0.1.md`
- `docs/runtime/MODEL_TOOL_REGISTRY_v0.1.md`
- `docs/runtime/ROUTING_ORCHESTRATION_POLICY_v0.1.md`
- `docs/runtime/FORECAST_RUN_LIFECYCLE_v0.1.md`

Registries:
- `models/model_registry.yaml`
- `tools/tool_registry.yaml`

Tests: `PYTHONPATH=runtime/src python -m unittest discover -s runtime/tests -v`

**ROOM 5B.1 = IMPLEMENTED DRAFT**  
**ROOM 5B.2 = IMPLEMENTED DRAFT**  
**ROOM 5B.3 = IMPLEMENTED DRAFT**  
**ROOM 5B.4 = IMPLEMENTED DRAFT**  
**ROOM 5 = NOT FROZEN**

> Implementation status: the runtime package is a small draft (types, registry validation, routing policy, lifecycle state machine). Platform adapters, observability backends, memory backends and the other entries marked `experimental` in `tools/tool_registry.yaml` are **not implemented**.
