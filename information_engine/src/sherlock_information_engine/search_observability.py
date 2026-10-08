from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Mapping

@dataclass(frozen=True, slots=True)
class SearchTraceEvent:
    event_type: str
    request_id: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    provider: str | None = None
    query: str | None = None
    provider_calls: int | None = None
    returned_result_count: int | None = None
    candidate_count: int | None = None
    tier: int | None = None
    escalation_reason: str | None = None
    latency_ms: float | None = None
    retries: int | None = None
    error_type: str | None = None
    cost_credits: float | None = None
    cutoff_rejections: int | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)

class SearchTrace:
    def __init__(self):
        self.events: list[SearchTraceEvent] = []

    def emit(self, event: SearchTraceEvent) -> None:
        self.events.append(event)
