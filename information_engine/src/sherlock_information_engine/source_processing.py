from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from hashlib import sha256
from typing import Mapping, Sequence
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from .search_models import SearchResult


class SourceLayer(str, Enum):
    PRIMARY = "primary"
    SECONDARY = "secondary"
    DERIVATIVE = "derivative"
    MIXED = "mixed"
    UNKNOWN = "unknown"


class DuplicateRelationship(str, Enum):
    ORIGINAL = "original"
    EXACT_DUPLICATE = "exact_duplicate"
    NEAR_DUPLICATE = "near_duplicate"
    COMMON_ORIGIN = "common_origin"
    SYNDICATED = "syndicated"
    SUSPECTED_DERIVATIVE = "suspected_derivative"
    INDEPENDENT = "independent"
    UNKNOWN = "unknown"


class ProcessingDecision(str, Enum):
    SURVIVED = "survived"
    REJECTED_EXACT_DUPLICATE = "rejected_exact_duplicate"
    REJECTED_NEAR_DUPLICATE = "rejected_near_duplicate"
    REJECTED_STRICT_CUTOFF = "rejected_strict_cutoff"
    REJECTED_MISSING_TIMESTAMP = "rejected_missing_timestamp"
    REJECTED_IRRELEVANT = "rejected_irrelevant"
    REJECTED_MALFORMED = "rejected_malformed"


class TemporalValidity(str, Enum):
    VALID = "valid"
    FUTURE_PUBLISHED = "future_published"
    UNKNOWN_PUBLICATION_TIME = "unknown_publication_time"
    OUTSIDE_REQUEST_WINDOW = "outside_request_window"


class RelevanceLevel(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    IRRELEVANT = "irrelevant"
    UNKNOWN = "unknown"


class DiscriminatingRelation(str, Enum):
    DIRECT = "direct"
    PARTIAL = "partial"
    NONE = "none"
    UNKNOWN = "unknown"


@dataclass(frozen=True, slots=True)
class ProcessedSource:
    """Runtime Room 4C output; not a Room 2 canonical object."""

    processed_source_id: str
    request_id: str
    search_result_id: str
    provider: str
    query: str
    title: str
    url: str
    canonical_url: str
    source_name: str | None
    author: str | None
    publication_time: datetime | None
    event_time: datetime | None
    retrieval_time: datetime
    language: str | None
    geography: str | None
    normalized_claim: str | None
    snippet: str | None
    content: str | None
    source_family: str
    source_layer: SourceLayer
    original_upstream_source: str | None
    origin_cluster_id: str
    duplicate_relationship: DuplicateRelationship
    related_search_result_ids: tuple[str, ...]
    temporal_validity: TemporalValidity
    relevance: RelevanceLevel
    relevance_reason: str
    discriminating_relation: DiscriminatingRelation
    contradiction_group_id: str | None
    contradiction_polarity: str | None
    observability_flags: tuple[str, ...]
    decision: ProcessingDecision
    decision_reason: str
    raw_metadata_reference: str | None = None
    raw_metadata: Mapping[str, object] = field(default_factory=dict)

    @property
    def survived(self) -> bool:
        return self.decision is ProcessingDecision.SURVIVED


@dataclass(frozen=True, slots=True)
class SourceProcessingYield:
    candidate_results_received: int
    survived_count: int
    unique_origin_count: int
    exact_duplicate_count: int
    near_duplicate_count: int
    derivative_or_common_origin_count: int
    materially_relevant_count: int
    independent_corroboration_count: int
    contradiction_group_count: int
    strict_cutoff_rejection_count: int
    missing_timestamp_rejection_count: int
    irrelevant_rejection_count: int
    malformed_rejection_count: int

    @property
    def duplicate_or_derivative_count(self) -> int:
        return self.exact_duplicate_count + self.near_duplicate_count + self.derivative_or_common_origin_count

    @property
    def duplicate_rate(self) -> float | None:
        if self.candidate_results_received == 0:
            return None
        return self.duplicate_or_derivative_count / self.candidate_results_received

    @property
    def common_origin_rate(self) -> float | None:
        if self.candidate_results_received == 0:
            return None
        return self.derivative_or_common_origin_count / self.candidate_results_received

    def as_health_metrics(self) -> dict[str, float | int | None]:
        return {
            "candidate_results_received": self.candidate_results_received,
            "unique_origin_count": self.unique_origin_count,
            "duplicate_or_derivative_count": self.duplicate_or_derivative_count,
            "materially_relevant_count": self.materially_relevant_count,
            "independent_corroboration_count": self.independent_corroboration_count,
            "contradiction_count": self.contradiction_group_count,
            "strict_cutoff_rejection_count": self.strict_cutoff_rejection_count,
            "duplicate_rate": self.duplicate_rate,
            "common_origin_rate": self.common_origin_rate,
        }


@dataclass(frozen=True, slots=True)
class SourceProcessingOutcome:
    request_id: str
    processed_sources: tuple[ProcessedSource, ...]
    survived_sources: tuple[ProcessedSource, ...]
    rejected_sources: tuple[ProcessedSource, ...]
    yield_metrics: SourceProcessingYield


@dataclass(frozen=True, slots=True)
class SourceProcessingConfig:
    near_duplicate_threshold: float = 0.86
    minimum_relevance_overlap: float = 0.08


class SourceProcessor:
    """Conservative Room 4C sieve; creates no EvidenceCard and no probability movement."""

    def __init__(self, config: SourceProcessingConfig | None = None) -> None:
        self.config = config or SourceProcessingConfig()

    def process(self, *, request: object, results: Sequence[SearchResult]) -> SourceProcessingOutcome:
        request_id = str(getattr(request, "request_id", "unknown_request"))
        strict_cutoff = bool(getattr(request, "strict_temporal_cutoff", False))
        cutoff = getattr(request, "information_cutoff", None)
        time_scope = getattr(request, "time_scope", None)

        processed: list[ProcessedSource] = []
        exact_duplicate_count = near_duplicate_count = derivative_count = 0
        cutoff_count = missing_timestamp_count = irrelevant_count = malformed_count = 0
        canonical_url_owner: dict[str, str] = {}
        content_fingerprints: dict[str, str] = {}
        accepted_texts: list[tuple[str, set[str]]] = []

        for item in results:
            try:
                item.validate()
            except Exception as exc:
                malformed_count += 1
                processed.append(self._malformed(request_id=request_id, item=item, reason=type(exc).__name__))
                continue

            canonical_url = canonicalize_url(item.url)
            normalized_claim = extract_claim(item)
            tokens = meaningful_tokens(" ".join(x for x in (item.title, item.snippet, item.content) if x))
            content_fp = fingerprint_tokens(tokens)

            temporal_validity, temporal_reason = temporal_status(
                item=item, strict_cutoff=strict_cutoff, cutoff=cutoff, time_scope=time_scope
            )
            if temporal_validity is TemporalValidity.FUTURE_PUBLISHED:
                cutoff_count += 1
                decision = ProcessingDecision.REJECTED_STRICT_CUTOFF
            elif temporal_validity is TemporalValidity.UNKNOWN_PUBLICATION_TIME and strict_cutoff:
                missing_timestamp_count += 1
                decision = ProcessingDecision.REJECTED_MISSING_TIMESTAMP
            elif temporal_validity is TemporalValidity.OUTSIDE_REQUEST_WINDOW:
                irrelevant_count += 1
                decision = ProcessingDecision.REJECTED_IRRELEVANT
            else:
                decision = ProcessingDecision.SURVIVED

            duplicate_relationship = DuplicateRelationship.ORIGINAL
            related_ids: list[str] = []

            if decision is ProcessingDecision.SURVIVED and canonical_url in canonical_url_owner:
                exact_duplicate_count += 1
                decision = ProcessingDecision.REJECTED_EXACT_DUPLICATE
                duplicate_relationship = DuplicateRelationship.EXACT_DUPLICATE
                related_ids.append(canonical_url_owner[canonical_url])
            elif decision is ProcessingDecision.SURVIVED and content_fp and content_fp in content_fingerprints:
                exact_duplicate_count += 1
                decision = ProcessingDecision.REJECTED_EXACT_DUPLICATE
                duplicate_relationship = DuplicateRelationship.EXACT_DUPLICATE
                related_ids.append(content_fingerprints[content_fp])

            if decision is ProcessingDecision.SURVIVED and tokens:
                best_id, best_sim = None, 0.0
                for prior_id, prior_tokens in accepted_texts:
                    sim = jaccard(tokens, prior_tokens)
                    if sim > best_sim:
                        best_id, best_sim = prior_id, sim
                if best_sim >= self.config.near_duplicate_threshold:
                    near_duplicate_count += 1
                    decision = ProcessingDecision.REJECTED_NEAR_DUPLICATE
                    duplicate_relationship = DuplicateRelationship.NEAR_DUPLICATE
                    if best_id:
                        related_ids.append(best_id)

            source_family = classify_source_family(item=item)
            source_layer, upstream, upstream_kind = classify_source_layer_and_origin(item)
            if duplicate_relationship is DuplicateRelationship.ORIGINAL and upstream_kind is not None:
                duplicate_relationship = upstream_kind
            origin_cluster_id = origin_cluster(item, canonical_url, upstream)

            if duplicate_relationship in {
                DuplicateRelationship.COMMON_ORIGIN,
                DuplicateRelationship.SYNDICATED,
                DuplicateRelationship.SUSPECTED_DERIVATIVE,
            }:
                derivative_count += 1

            relevance, relevance_reason = assess_relevance(
                request=request, item=item, minimum_overlap=self.config.minimum_relevance_overlap
            )
            if decision is ProcessingDecision.SURVIVED and relevance is RelevanceLevel.IRRELEVANT:
                decision = ProcessingDecision.REJECTED_IRRELEVANT
                irrelevant_count += 1

            discrim = assess_discriminating_relation(request=request, item=item)
            contradiction_group_id, polarity = contradiction_hint(item)
            obs_flags = observability_flags(request=request, item=item)

            if decision is ProcessingDecision.SURVIVED:
                canonical_url_owner.setdefault(canonical_url, item.result_id)
                if content_fp:
                    content_fingerprints.setdefault(content_fp, item.result_id)
                if tokens:
                    accepted_texts.append((item.result_id, tokens))

            processed.append(
                ProcessedSource(
                    processed_source_id=processed_source_id(item.result_id, origin_cluster_id),
                    request_id=request_id,
                    search_result_id=item.result_id,
                    provider=item.provider,
                    query=item.query,
                    title=item.title,
                    url=item.url,
                    canonical_url=canonical_url,
                    source_name=item.source,
                    author=item.author,
                    publication_time=item.publication_time,
                    event_time=item.event_time,
                    retrieval_time=item.retrieval_time,
                    language=item.language,
                    geography=item.geography,
                    normalized_claim=normalized_claim,
                    snippet=item.snippet,
                    content=item.content,
                    source_family=source_family,
                    source_layer=source_layer,
                    original_upstream_source=upstream,
                    origin_cluster_id=origin_cluster_id,
                    duplicate_relationship=duplicate_relationship,
                    related_search_result_ids=tuple(dict.fromkeys(related_ids)),
                    temporal_validity=temporal_validity,
                    relevance=relevance,
                    relevance_reason=relevance_reason,
                    discriminating_relation=discrim,
                    contradiction_group_id=contradiction_group_id,
                    contradiction_polarity=polarity,
                    observability_flags=obs_flags,
                    decision=decision,
                    decision_reason=decision_reason(decision, temporal_reason, relevance_reason),
                    raw_metadata_reference=item.raw_metadata_reference,
                    raw_metadata=dict(item.raw_metadata),
                )
            )

        survived = tuple(x for x in processed if x.survived)
        rejected = tuple(x for x in processed if not x.survived)
        origins = {x.origin_cluster_id for x in survived}
        relevant = [x for x in survived if x.relevance in {RelevanceLevel.HIGH, RelevanceLevel.MEDIUM}]
        relevant_origins = {x.origin_cluster_id for x in relevant}
        contradiction_groups = {x.contradiction_group_id for x in survived if x.contradiction_group_id}
        contradictory = 0
        for group in contradiction_groups:
            polarities = {
                x.contradiction_polarity
                for x in survived
                if x.contradiction_group_id == group and x.contradiction_polarity
            }
            if len(polarities) > 1:
                contradictory += 1

        metrics = SourceProcessingYield(
            candidate_results_received=len(results),
            survived_count=len(survived),
            unique_origin_count=len(origins),
            exact_duplicate_count=exact_duplicate_count,
            near_duplicate_count=near_duplicate_count,
            derivative_or_common_origin_count=derivative_count,
            materially_relevant_count=len(relevant),
            independent_corroboration_count=len(relevant_origins),
            contradiction_group_count=contradictory,
            strict_cutoff_rejection_count=cutoff_count,
            missing_timestamp_rejection_count=missing_timestamp_count,
            irrelevant_rejection_count=irrelevant_count,
            malformed_rejection_count=malformed_count,
        )
        return SourceProcessingOutcome(request_id, tuple(processed), survived, rejected, metrics)

    @staticmethod
    def _malformed(*, request_id: str, item: object, reason: str) -> ProcessedSource:
        result_id = str(getattr(item, "result_id", "malformed"))
        url = str(getattr(item, "url", ""))
        retrieval_time = getattr(item, "retrieval_time", None)
        if not isinstance(retrieval_time, datetime):
            from datetime import timezone
            retrieval_time = datetime.now(timezone.utc)
        return ProcessedSource(
            processed_source_id=processed_source_id(result_id, "origin_malformed"),
            request_id=request_id,
            search_result_id=result_id,
            provider=str(getattr(item, "provider", "")),
            query=str(getattr(item, "query", "")),
            title=str(getattr(item, "title", "")),
            url=url,
            canonical_url=canonicalize_url(url) if url else "",
            source_name=getattr(item, "source", None),
            author=getattr(item, "author", None),
            publication_time=getattr(item, "publication_time", None),
            event_time=getattr(item, "event_time", None),
            retrieval_time=retrieval_time,
            language=getattr(item, "language", None),
            geography=getattr(item, "geography", None),
            normalized_claim=None,
            snippet=getattr(item, "snippet", None),
            content=getattr(item, "content", None),
            source_family="unknown",
            source_layer=SourceLayer.UNKNOWN,
            original_upstream_source=None,
            origin_cluster_id="origin_malformed",
            duplicate_relationship=DuplicateRelationship.UNKNOWN,
            related_search_result_ids=(),
            temporal_validity=TemporalValidity.UNKNOWN_PUBLICATION_TIME,
            relevance=RelevanceLevel.UNKNOWN,
            relevance_reason="malformed input could not be assessed",
            discriminating_relation=DiscriminatingRelation.UNKNOWN,
            contradiction_group_id=None,
            contradiction_polarity=None,
            observability_flags=("malformed_input",),
            decision=ProcessingDecision.REJECTED_MALFORMED,
            decision_reason=f"malformed SearchResult: {reason}",
            raw_metadata_reference=getattr(item, "raw_metadata_reference", None),
            raw_metadata={},
        )


def canonicalize_url(url: str) -> str:
    parts = urlsplit(url.strip())
    scheme = (parts.scheme or "https").lower()
    netloc = parts.netloc.lower()
    path = re.sub(r"/+$", "", parts.path or "/") or "/"
    tracking_names = {"fbclid", "gclid", "mc_cid", "mc_eid"}
    query = [
        (k, v)
        for k, v in parse_qsl(parts.query, keep_blank_values=True)
        if not k.lower().startswith("utm_") and k.lower() not in tracking_names
    ]
    query.sort()
    return urlunsplit((scheme, netloc, path, urlencode(query), ""))


def meaningful_tokens(text: str) -> set[str]:
    words = re.findall(r"[a-z0-9]{3,}", text.lower())
    stop = {
        "the","and","for","that","this","with","from","have","has","was","were","will","into",
        "its","their","about","after","before","under","over","said","says","according","report",
    }
    return {w for w in words if w not in stop}


def fingerprint_tokens(tokens: set[str]) -> str | None:
    if not tokens:
        return None
    return sha256(" ".join(sorted(tokens)).encode("utf-8")).hexdigest()


def jaccard(left: set[str], right: set[str]) -> float:
    union = left | right
    return len(left & right) / len(union) if union else 0.0


def extract_claim(item: SearchResult) -> str | None:
    explicit = item.raw_metadata.get("normalized_claim") if item.raw_metadata else None
    if isinstance(explicit, str) and explicit.strip():
        return explicit.strip()
    text = (item.snippet or item.content or item.title or "").strip()
    if not text:
        return None
    return re.split(r"(?<=[.!?])\s+", text, maxsplit=1)[0][:800]


def classify_source_layer_and_origin(
    item: SearchResult,
) -> tuple[SourceLayer, str | None, DuplicateRelationship | None]:
    meta = item.raw_metadata or {}
    layer = str(meta.get("source_layer") or "").lower()
    parsed = SourceLayer(layer) if layer in {x.value for x in SourceLayer} else infer_source_layer(item)
    upstream = first_nonempty(
        meta.get("original_source"),
        meta.get("upstream_source"),
        meta.get("original_url"),
        meta.get("wire_source"),
        meta.get("source_origin"),
    )
    relationship = None
    syndication = str(meta.get("syndicated") or "").lower()
    derivative = str(meta.get("derivative") or "").lower()
    if syndication in {"1", "true", "yes"}:
        relationship = DuplicateRelationship.SYNDICATED
        parsed = SourceLayer.DERIVATIVE
    elif derivative in {"1", "true", "yes"}:
        relationship = DuplicateRelationship.SUSPECTED_DERIVATIVE
        parsed = SourceLayer.DERIVATIVE
    elif upstream:
        relationship = DuplicateRelationship.COMMON_ORIGIN
        if parsed is SourceLayer.UNKNOWN:
            parsed = SourceLayer.DERIVATIVE

    text = " ".join(x for x in (item.title, item.snippet, item.content) if x)
    wire_match = re.search(
        r"\b(?:according to|reported by|first reported by|via)\s+(Reuters|Associated Press|AP|AFP|Bloomberg)\b",
        text,
        re.IGNORECASE,
    )
    if wire_match and not upstream:
        upstream = wire_match.group(1)
        relationship = DuplicateRelationship.COMMON_ORIGIN
        if parsed is SourceLayer.UNKNOWN:
            parsed = SourceLayer.DERIVATIVE
    return parsed, upstream, relationship


def infer_source_layer(item: SearchResult) -> SourceLayer:
    meta = item.raw_metadata or {}
    url = item.url.lower()
    source = (item.source or "").lower()
    source_type = str(meta.get("source_type") or meta.get("type") or "").lower()
    primary_markers = (
        ".gov", ".mil", "parliament", "congress", "senate", "court", "tribunal",
        "sec.gov", "europa.eu", "who.int", "imf.org", "worldbank.org",
    )
    if source_type in {"official", "primary", "filing", "regulatory", "court", "statistics"}:
        return SourceLayer.PRIMARY
    if any(marker in url or marker in source for marker in primary_markers):
        return SourceLayer.PRIMARY
    if source_type in {"wire", "news", "journalism", "analysis", "academic"}:
        return SourceLayer.SECONDARY
    return SourceLayer.UNKNOWN


def classify_source_family(*, item: SearchResult) -> str:
    meta = item.raw_metadata or {}
    explicit = first_nonempty(meta.get("source_family"), meta.get("family"))
    if explicit:
        return explicit
    url = item.url.lower()
    source = (item.source or "").lower()
    text = f"{source} {url}"
    if any(x in text for x in (".gov", "europa.eu", "parliament", "congress", "court")):
        return "official / primary"
    if any(x in text for x in ("sec.gov", "investor", "filing")):
        return "company filing"
    if any(x in text for x in ("bls.gov", "bea.gov", "census.gov", "ecb.europa.eu", "fred.stlouisfed.org")):
        return "official statistics"
    if any(x in text for x in ("arxiv.org", "doi.org", "nature.com", "science.org", "ssrn.com")):
        return "academic"
    if "understandingwar.org" in text or source == "isw":
        return "specialist analysis"
    if any(x in source for x in ("reuters", "associated press", "guardian", "bbc", "financial times")):
        return "credible journalism"
    if "observatory" in source or "observatory" in url:
        return "Observatory feed"
    if "osint" in source or str(meta.get("source_type") or "").lower() == "osint":
        return "OSINT"
    if "market" in source or str(meta.get("source_type") or "").lower() == "market":
        return "market signal"
    return "unknown"


def origin_cluster(item: SearchResult, canonical_url: str, upstream: str | None) -> str:
    meta = item.raw_metadata or {}
    explicit = first_nonempty(
        meta.get("origin_cluster_id"),
        meta.get("common_origin_id"),
        meta.get("upstream_id"),
    )
    basis = explicit or upstream or canonical_url
    return "origin_" + sha256(str(basis).strip().lower().encode("utf-8")).hexdigest()[:20]


def assess_relevance(
    *, request: object, item: SearchResult, minimum_overlap: float
) -> tuple[RelevanceLevel, str]:
    target_parts = [
        str(getattr(request, "target_uncertainty", "") or ""),
        str(getattr(request, "desired_information", "") or ""),
        str(getattr(request, "discriminating_observation", "") or ""),
    ]
    target_tokens = meaningful_tokens(" ".join(target_parts))
    item_tokens = meaningful_tokens(" ".join(x for x in (item.title, item.snippet, item.content) if x))
    if not target_tokens:
        return RelevanceLevel.UNKNOWN, "request contains no lexical target for relevance assessment"
    if not item_tokens:
        return RelevanceLevel.IRRELEVANT, "retrieved result contains no assessable text"
    overlap = len(target_tokens & item_tokens) / len(target_tokens)
    if overlap >= 0.35:
        return RelevanceLevel.HIGH, f"strong lexical overlap with request objective ({overlap:.2f})"
    if overlap >= 0.16:
        return RelevanceLevel.MEDIUM, f"material lexical overlap with request objective ({overlap:.2f})"
    if overlap >= minimum_overlap:
        return RelevanceLevel.LOW, f"weak topical overlap with request objective ({overlap:.2f})"
    return RelevanceLevel.IRRELEVANT, f"insufficient overlap with request objective ({overlap:.2f})"


def assess_discriminating_relation(*, request: object, item: SearchResult) -> DiscriminatingRelation:
    observation = str(getattr(request, "discriminating_observation", "") or "")
    if not observation:
        return DiscriminatingRelation.UNKNOWN
    obs_tokens = meaningful_tokens(observation)
    if not obs_tokens:
        return DiscriminatingRelation.UNKNOWN
    item_tokens = meaningful_tokens(" ".join(x for x in (item.title, item.snippet, item.content) if x))
    overlap = len(obs_tokens & item_tokens) / len(obs_tokens)
    if overlap >= 0.35:
        return DiscriminatingRelation.DIRECT
    if overlap >= 0.10:
        return DiscriminatingRelation.PARTIAL
    return DiscriminatingRelation.NONE


def contradiction_hint(item: SearchResult) -> tuple[str | None, str | None]:
    meta = item.raw_metadata or {}
    key = first_nonempty(meta.get("claim_key"), meta.get("contradiction_group"))
    polarity = first_nonempty(meta.get("claim_polarity"), meta.get("polarity"))
    if key:
        group = "contradiction_" + sha256(str(key).strip().lower().encode("utf-8")).hexdigest()[:18]
        return group, polarity
    return None, None


def observability_flags(*, request: object, item: SearchResult) -> tuple[str, ...]:
    flags = [str(x) for x in getattr(request, "observability_concerns", ()) or ()]
    flags.extend(getattr(x, "value", str(x)) for x in getattr(request, "coverage_risks", ()) or ())
    if item.publication_time is None:
        flags.append("missing_publication_time")
    if item.event_time is None:
        flags.append("missing_event_time")
    if "observatory" in (item.source or "").lower():
        flags.append("observatory_source")
    return tuple(dict.fromkeys(x for x in flags if x))


def temporal_status(*, item: SearchResult, strict_cutoff: bool, cutoff: datetime | None, time_scope: object | None):
    if strict_cutoff:
        if cutoff is None:
            raise ValueError("strict_temporal_cutoff requires information_cutoff")
        if item.publication_time is None:
            return TemporalValidity.UNKNOWN_PUBLICATION_TIME, "publication time missing under strict cutoff"
        if item.publication_time > cutoff:
            return TemporalValidity.FUTURE_PUBLISHED, "publication occurred after information cutoff"
    if time_scope is not None and item.event_time is not None:
        start = getattr(time_scope, "event_time_start", None)
        end = getattr(time_scope, "event_time_end", None)
        if start and item.event_time < start:
            return TemporalValidity.OUTSIDE_REQUEST_WINDOW, "event time precedes requested event window"
        if end and item.event_time > end:
            return TemporalValidity.OUTSIDE_REQUEST_WINDOW, "event time follows requested event window"
    if time_scope is not None and item.publication_time is not None:
        start = getattr(time_scope, "publication_time_start", None)
        end = getattr(time_scope, "publication_time_end", None)
        if start and item.publication_time < start:
            return TemporalValidity.OUTSIDE_REQUEST_WINDOW, "publication precedes requested publication window"
        if end and item.publication_time > end:
            return TemporalValidity.OUTSIDE_REQUEST_WINDOW, "publication follows requested publication window"
    return TemporalValidity.VALID, "temporal constraints satisfied"


def decision_reason(decision, temporal_reason, relevance_reason):
    if decision is ProcessingDecision.SURVIVED:
        return "survived Room 4C sieve"
    if decision is ProcessingDecision.REJECTED_EXACT_DUPLICATE:
        return "exact duplicate of an already processed candidate"
    if decision is ProcessingDecision.REJECTED_NEAR_DUPLICATE:
        return "practical near-duplicate of an already processed candidate"
    if decision in {ProcessingDecision.REJECTED_STRICT_CUTOFF, ProcessingDecision.REJECTED_MISSING_TIMESTAMP}:
        return temporal_reason
    if decision is ProcessingDecision.REJECTED_IRRELEVANT:
        return relevance_reason
    if decision is ProcessingDecision.REJECTED_MALFORMED:
        return "malformed SearchResult"
    return decision.value


def processed_source_id(search_result_id: str, origin_cluster_id: str) -> str:
    raw = f"{search_result_id}\n{origin_cluster_id}".encode("utf-8")
    return "ps_" + sha256(raw).hexdigest()[:24]


def first_nonempty(*values: object) -> str | None:
    for value in values:
        if isinstance(value, str) and value.strip():
            return value.strip()
    return None
