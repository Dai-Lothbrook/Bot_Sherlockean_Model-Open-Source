from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Mapping, Sequence
from uuid import uuid4


DEFAULT_RETRIEVAL_POLICY_ID = "staged_6_9_12_15_v0_1"


class RequestType(str, Enum):
    RESOLVER_LOOKUP = "resolver_lookup"
    CURRENT_EVIDENCE = "current_evidence"
    HISTORICAL_REFERENCE_CLASS = "historical_reference_class"
    RIVAL_FALSIFICATION = "rival_falsification"
    MONITORING_SIGNPOST = "monitoring_signpost"
    STRICT_CUTOFF_BACKTEST = "strict_cutoff_backtest"
    OTHER = "other"


class SearchMode(str, Enum):
    TARGETED = "targeted"
    TARGETED_THEN_BROADEN = "targeted_then_broaden"
    BROAD_MAPPING = "broad_mapping"
    RESOLVER_LOOKUP = "resolver_lookup"
    HISTORICAL_REFERENCE = "historical_reference"
    MONITORING_FOLLOWUP = "monitoring_followup"
    RIVAL_OR_FALSIFICATION = "rival_or_falsification"


class SignalClass(str, Enum):
    DECISIVE = "decisive"
    ACCUMULATIVE = "accumulative"
    SENTINEL = "sentinel"
    DISCONFIRMING = "disconfirming"
    ORDINARY = "ordinary"
    UNKNOWN = "unknown"


class DirectionalRole(str, Enum):
    SUPPORTS_UP = "supports_up"
    SUPPORTS_DOWN = "supports_down"
    NEUTRAL_OR_CONTEXTUAL = "neutral_or_contextual"
    UNKNOWN = "unknown"


class SignalPriority(str, Enum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    UNKNOWN = "unknown"


class IndependenceRequirement(str, Enum):
    NONE = "none"
    PREFER_INDEPENDENT = "prefer_independent"
    REQUIRE_INDEPENDENT_CORROBORATION = "require_independent_corroboration"
    ASSESS_COMMON_ORIGIN = "assess_common_origin"


class CoverageRisk(str, Enum):
    UNDERCOVERED = "undercovered"
    NORMALLY_COVERED = "normally_covered"
    OVERCOVERED = "overcovered"
    SELECTIVE_DISCLOSURE = "selective_disclosure"
    INSTITUTIONAL_OPACITY = "institutional_opacity"
    LANGUAGE_OR_GEOGRAPHIC_BIAS = "language_or_geographic_bias"
    REPORTING_BIAS = "reporting_bias"
    UNKNOWN = "unknown"


class Priority(str, Enum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    URGENT = "urgent"


@dataclass(frozen=True, slots=True)
class TimeScope:
    """Event-time and publication-time bounds for the requested information.

    Event time describes when the underlying event/measurement occurred. Publication time
    describes when the information became available. They are intentionally separate so
    historical backtests can enforce publication cutoffs without confusing them with event time.
    """

    event_time_start: datetime | None = None
    event_time_end: datetime | None = None
    publication_time_start: datetime | None = None
    publication_time_end: datetime | None = None

    def validate(self) -> None:
        for field_name, value in (
            ("event_time_start", self.event_time_start),
            ("event_time_end", self.event_time_end),
            ("publication_time_start", self.publication_time_start),
            ("publication_time_end", self.publication_time_end),
        ):
            _require_aware_datetime(value, field_name)

        if self.event_time_start and self.event_time_end and self.event_time_start > self.event_time_end:
            raise ValueError("time_scope.event_time_start must not be after event_time_end")
        if (
            self.publication_time_start
            and self.publication_time_end
            and self.publication_time_start > self.publication_time_end
        ):
            raise ValueError("time_scope.publication_time_start must not be after publication_time_end")


@dataclass(frozen=True, slots=True)
class ResearchRequest:
    """Operational Room 3 -> Room 4A investigation contract.

    ResearchRequest captures the epistemic objective before retrieval. It is not a Room 2
    canonical object, contains no provider/API credential logic, creates no EvidenceCard, and
    encodes no probability update. Room 4B interprets ``retrieval_policy_id`` at execution time.
    """

    request_id: str
    question_id: str
    requested_by_skill: str
    request_type: RequestType
    target_uncertainty: str
    decision_dependency: str
    desired_information: str
    stop_condition: str
    escalation_condition: str
    retrieval_policy_id: str = DEFAULT_RETRIEVAL_POLICY_ID
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    object_version: str = "0.1"
    forecast_run_id: str | None = None
    linked_hypothesis_ids: tuple[str, ...] = ()
    linked_reference_class_ids: tuple[str, ...] = ()
    linked_signpost: str | None = None
    discriminating_observation: str | None = None
    signal_class: SignalClass = SignalClass.UNKNOWN
    directional_role: DirectionalRole = DirectionalRole.UNKNOWN
    signal_priority: SignalPriority = SignalPriority.UNKNOWN
    desired_source_families: tuple[str, ...] = ()
    time_scope: TimeScope = field(default_factory=TimeScope)
    information_cutoff: datetime | None = None
    strict_temporal_cutoff: bool = False
    independence_requirement: IndependenceRequirement = IndependenceRequirement.NONE
    observability_concerns: tuple[str, ...] = ()
    coverage_risks: tuple[CoverageRisk, ...] = ()
    search_mode: SearchMode = SearchMode.TARGETED_THEN_BROADEN
    priority: Priority = Priority.NORMAL
    domain_profile_id: str | None = None
    notes: str | None = None

    @classmethod
    def create(
        cls,
        *,
        question_id: str,
        requested_by_skill: str,
        request_type: RequestType,
        target_uncertainty: str,
        decision_dependency: str,
        desired_information: str,
        stop_condition: str,
        escalation_condition: str,
        retrieval_policy_id: str = DEFAULT_RETRIEVAL_POLICY_ID,
        **kwargs: Any,
    ) -> "ResearchRequest":
        request = cls(
            request_id=f"rr_{uuid4().hex}",
            question_id=question_id,
            requested_by_skill=requested_by_skill,
            request_type=request_type,
            target_uncertainty=target_uncertainty,
            decision_dependency=decision_dependency,
            desired_information=desired_information,
            stop_condition=stop_condition,
            escalation_condition=escalation_condition,
            retrieval_policy_id=retrieval_policy_id,
            **kwargs,
        )
        request.validate()
        return request

    def validate(self) -> None:
        for field_name in (
            "request_id",
            "question_id",
            "requested_by_skill",
            "target_uncertainty",
            "decision_dependency",
            "desired_information",
            "stop_condition",
            "escalation_condition",
            "retrieval_policy_id",
            "object_version",
        ):
            _require_text(getattr(self, field_name), field_name)

        _require_aware_datetime(self.created_at, "created_at", required=True)
        _require_aware_datetime(self.information_cutoff, "information_cutoff")

        if self.forecast_run_id is not None:
            _require_text(self.forecast_run_id, "forecast_run_id")
        if self.linked_signpost is not None:
            _require_text(self.linked_signpost, "linked_signpost")
        if self.discriminating_observation is not None:
            _require_text(self.discriminating_observation, "discriminating_observation")
        if self.domain_profile_id is not None:
            _require_text(self.domain_profile_id, "domain_profile_id")
        if self.notes is not None:
            _require_text(self.notes, "notes")

        _require_unique_nonempty(self.linked_hypothesis_ids, "linked_hypothesis_ids")
        _require_unique_nonempty(self.linked_reference_class_ids, "linked_reference_class_ids")
        _require_unique_nonempty(self.desired_source_families, "desired_source_families")
        _require_unique_nonempty(self.observability_concerns, "observability_concerns")
        _require_unique_enum(self.coverage_risks, "coverage_risks")
        self.time_scope.validate()

        if self.strict_temporal_cutoff and self.information_cutoff is None:
            raise ValueError("strict_temporal_cutoff requires information_cutoff")

        if self.strict_temporal_cutoff and self.information_cutoff is not None:
            publication_bounds = (
                self.time_scope.publication_time_start,
                self.time_scope.publication_time_end,
            )
            if any(bound and bound > self.information_cutoff for bound in publication_bounds):
                raise ValueError("publication-time constraints must not exceed a strict information_cutoff")

        if self.request_type is RequestType.STRICT_CUTOFF_BACKTEST:
            if not self.strict_temporal_cutoff or self.information_cutoff is None:
                raise ValueError(
                    "strict_cutoff_backtest requires strict_temporal_cutoff=true and information_cutoff"
                )

        if self.request_type is RequestType.RIVAL_FALSIFICATION and not self.discriminating_observation:
            raise ValueError("rival_falsification requires discriminating_observation")

        if self.request_type is RequestType.MONITORING_SIGNPOST:
            if not self.linked_signpost:
                raise ValueError("monitoring_signpost requires linked_signpost")
            if not self.discriminating_observation:
                raise ValueError("monitoring_signpost requires discriminating_observation")

        _validate_mode_for_request(self.request_type, self.search_mode)

        if CoverageRisk.NORMALLY_COVERED in self.coverage_risks and len(self.coverage_risks) > 1:
            raise ValueError("normally_covered must not be combined with other coverage_risks")

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable runtime handoff representation."""

        self.validate()
        raw = asdict(self)
        raw["request_type"] = self.request_type.value
        raw["signal_class"] = self.signal_class.value
        raw["directional_role"] = self.directional_role.value
        raw["signal_priority"] = self.signal_priority.value
        raw["independence_requirement"] = self.independence_requirement.value
        raw["coverage_risks"] = [item.value for item in self.coverage_risks]
        raw["search_mode"] = self.search_mode.value
        raw["priority"] = self.priority.value
        raw["created_at"] = self.created_at.isoformat()
        raw["information_cutoff"] = _iso(self.information_cutoff)
        raw["linked_hypothesis_ids"] = list(self.linked_hypothesis_ids)
        raw["linked_reference_class_ids"] = list(self.linked_reference_class_ids)
        raw["desired_source_families"] = list(self.desired_source_families)
        raw["observability_concerns"] = list(self.observability_concerns)
        raw["time_scope"] = {
            "event_time_start": _iso(self.time_scope.event_time_start),
            "event_time_end": _iso(self.time_scope.event_time_end),
            "publication_time_start": _iso(self.time_scope.publication_time_start),
            "publication_time_end": _iso(self.time_scope.publication_time_end),
        }
        return raw

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> "ResearchRequest":
        """Parse and validate a Room 4A payload.

        ``requesting_skill`` is accepted only as a migration alias for the immediately preceding
        draft; serialized v0.1 output always uses ``requested_by_skill``.
        """

        scope = payload.get("time_scope") or {}
        requested_by_skill = payload.get("requested_by_skill", payload.get("requesting_skill"))
        if requested_by_skill is None:
            raise ValueError("requested_by_skill is required")

        request = cls(
            request_id=str(payload["request_id"]),
            question_id=str(payload["question_id"]),
            forecast_run_id=_optional_text(payload.get("forecast_run_id")),
            requested_by_skill=str(requested_by_skill),
            request_type=RequestType(payload["request_type"]),
            target_uncertainty=str(payload["target_uncertainty"]),
            decision_dependency=str(payload["decision_dependency"]),
            linked_hypothesis_ids=tuple(payload.get("linked_hypothesis_ids") or ()),
            linked_reference_class_ids=tuple(payload.get("linked_reference_class_ids") or ()),
            linked_signpost=_optional_text(payload.get("linked_signpost")),
            desired_information=str(payload["desired_information"]),
            discriminating_observation=_optional_text(payload.get("discriminating_observation")),
            signal_class=SignalClass(payload.get("signal_class", "unknown")),
            directional_role=DirectionalRole(payload.get("directional_role", "unknown")),
            signal_priority=SignalPriority(payload.get("signal_priority", "unknown")),
            desired_source_families=tuple(payload.get("desired_source_families") or ()),
            time_scope=TimeScope(
                event_time_start=_parse_dt(scope.get("event_time_start")),
                event_time_end=_parse_dt(scope.get("event_time_end")),
                publication_time_start=_parse_dt(scope.get("publication_time_start")),
                publication_time_end=_parse_dt(scope.get("publication_time_end")),
            ),
            information_cutoff=_parse_dt(payload.get("information_cutoff")),
            strict_temporal_cutoff=bool(payload.get("strict_temporal_cutoff", False)),
            independence_requirement=IndependenceRequirement(
                payload.get("independence_requirement", "none")
            ),
            observability_concerns=tuple(payload.get("observability_concerns") or ()),
            coverage_risks=tuple(CoverageRisk(item) for item in payload.get("coverage_risks") or ()),
            search_mode=SearchMode(payload.get("search_mode", "targeted_then_broaden")),
            retrieval_policy_id=str(
                payload.get("retrieval_policy_id", DEFAULT_RETRIEVAL_POLICY_ID)
            ),
            stop_condition=str(payload["stop_condition"]),
            escalation_condition=str(payload["escalation_condition"]),
            priority=Priority(payload.get("priority", "normal")),
            domain_profile_id=_optional_text(payload.get("domain_profile_id")),
            created_at=_parse_dt(payload.get("created_at")) or datetime.now(timezone.utc),
            object_version=str(payload.get("object_version", "0.1")),
            notes=_optional_text(payload.get("notes")),
        )
        request.validate()
        return request


def _validate_mode_for_request(request_type: RequestType, mode: SearchMode) -> None:
    compatible: dict[RequestType, set[SearchMode]] = {
        RequestType.RESOLVER_LOOKUP: {
            SearchMode.RESOLVER_LOOKUP,
            SearchMode.TARGETED,
            SearchMode.TARGETED_THEN_BROADEN,
        },
        RequestType.HISTORICAL_REFERENCE_CLASS: {
            SearchMode.HISTORICAL_REFERENCE,
            SearchMode.TARGETED,
            SearchMode.TARGETED_THEN_BROADEN,
            SearchMode.BROAD_MAPPING,
        },
        RequestType.RIVAL_FALSIFICATION: {
            SearchMode.RIVAL_OR_FALSIFICATION,
            SearchMode.TARGETED,
            SearchMode.TARGETED_THEN_BROADEN,
        },
        RequestType.MONITORING_SIGNPOST: {
            SearchMode.MONITORING_FOLLOWUP,
            SearchMode.TARGETED,
            SearchMode.TARGETED_THEN_BROADEN,
        },
        RequestType.STRICT_CUTOFF_BACKTEST: {
            SearchMode.HISTORICAL_REFERENCE,
            SearchMode.TARGETED,
            SearchMode.TARGETED_THEN_BROADEN,
            SearchMode.BROAD_MAPPING,
        },
    }
    allowed = compatible.get(request_type)
    if allowed is not None and mode not in allowed:
        rendered = ", ".join(sorted(item.value for item in allowed))
        raise ValueError(f"{request_type.value} incompatible with search_mode={mode.value}; allowed: {rendered}")


def _require_text(value: str, name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")


def _require_unique_nonempty(values: Sequence[str], name: str) -> None:
    normalized: list[str] = []
    for value in values:
        _require_text(value, name)
        normalized.append(value.strip())
    if len(normalized) != len(set(normalized)):
        raise ValueError(f"{name} must not contain duplicates")


def _require_unique_enum(values: Sequence[Enum], name: str) -> None:
    rendered = [value.value for value in values]
    if len(rendered) != len(set(rendered)):
        raise ValueError(f"{name} must not contain duplicates")


def _require_aware_datetime(
    value: datetime | None,
    name: str,
    *,
    required: bool = False,
) -> None:
    if value is None:
        if required:
            raise ValueError(f"{name} is required")
        return
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError(f"{name} must be timezone-aware")


def _optional_text(value: Any) -> str | None:
    if value is None:
        return None
    return str(value)


def _parse_dt(value: Any) -> datetime | None:
    if value in (None, ""):
        return None
    if isinstance(value, datetime):
        return value
    return datetime.fromisoformat(str(value))


def _iso(value: datetime | None) -> str | None:
    return value.isoformat() if value is not None else None
