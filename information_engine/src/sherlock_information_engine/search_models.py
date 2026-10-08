from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from hashlib import sha256
from typing import Any, Mapping

class CutoffDisposition(str, Enum):
    ACCEPTED = "accepted"
    FUTURE_PUBLISHED = "future_published"
    UNKNOWN_PUBLICATION_TIME = "unknown_publication_time"

def utcnow() -> datetime:
    return datetime.now(timezone.utc)

def ensure_aware(value: datetime | None, name: str) -> None:
    if value is not None and (value.tzinfo is None or value.utcoffset() is None):
        raise ValueError(f"{name} must be timezone-aware")

def parse_datetime(value: Any) -> datetime | None:
    if value in (None, ""):
        return None
    if isinstance(value, datetime):
        return value if value.tzinfo else value.replace(tzinfo=timezone.utc)
    text = str(value).strip()
    if not text:
        return None
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(text)
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except ValueError:
        from email.utils import parsedate_to_datetime
        try:
            dt = parsedate_to_datetime(str(value))
            return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
        except Exception:
            return None

@dataclass(frozen=True, slots=True)
class SearchResult:
    result_id: str
    provider: str
    query: str
    title: str
    url: str
    source: str | None = None
    author: str | None = None
    publication_time: datetime | None = None
    retrieval_time: datetime = field(default_factory=utcnow)
    event_time: datetime | None = None
    language: str | None = None
    geography: str | None = None
    snippet: str | None = None
    content: str | None = None
    provider_rank: int | None = None
    provider_score: float | None = None
    raw_metadata_reference: str | None = None
    raw_metadata: Mapping[str, Any] = field(default_factory=dict)

    @staticmethod
    def stable_id(provider: str, url: str, title: str) -> str:
        raw = f"{provider}\n{url}\n{title}".encode("utf-8")
        return "sr_" + sha256(raw).hexdigest()[:24]

    def validate(self) -> None:
        for name, value in (
            ("result_id", self.result_id),
            ("provider", self.provider),
            ("query", self.query),
            ("title", self.title),
            ("url", self.url),
        ):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be non-empty")
        ensure_aware(self.publication_time, "publication_time")
        ensure_aware(self.retrieval_time, "retrieval_time")
        ensure_aware(self.event_time, "event_time")

@dataclass(frozen=True, slots=True)
class ProviderResponse:
    provider: str
    query: str
    results: tuple[SearchResult, ...]
    latency_ms: float
    retry_count: int = 0
    cost_credits: float | None = None
    request_reference: str | None = None

@dataclass(frozen=True, slots=True)
class QuarantinedResult:
    result: SearchResult
    disposition: CutoffDisposition
    reason: str

@dataclass(frozen=True, slots=True)
class CandidateAssessment:
    duplicate_rate: float | None = None
    common_origin_rate: float | None = None
    duplicate_concentration: bool = False
    missing_primary_source: bool = False
    unresolved_material_contradiction: bool = False
    discriminating_observation_missing: bool = False
    rival_insufficiently_tested: bool = False
    source_family_gap: bool = False
    material_ambiguity: bool = False
    independent_sources_disagree: bool = False
    environment_undercovered: bool = False
    environment_noisy: bool = False
    environment_selective: bool = False
    environment_adversarial: bool = False
    high_risk_high_value: bool = False
    observability_poor: bool = False
    critical_pathway_untested: bool = False

@dataclass(frozen=True, slots=True)
class RetrievalOutcome:
    request_id: str
    query_history: tuple[str, ...]
    provider_history: tuple[str, ...]
    accepted_results: tuple[SearchResult, ...]
    quarantined_results: tuple[QuarantinedResult, ...]
    tier_reached: int
    escalation_reasons: tuple[str, ...]
    residual_uncertainty: bool
    trace_events: tuple[object, ...]
    health_reports: tuple[object, ...]
