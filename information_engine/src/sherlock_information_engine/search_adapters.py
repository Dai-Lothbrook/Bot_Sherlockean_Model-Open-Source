from __future__ import annotations
import os, time
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, Mapping, Sequence
from urllib.parse import urlparse

from .search_http import HttpTransport, StdlibHttpTransport
from .search_models import ProviderResponse, SearchResult, parse_datetime, utcnow

class SearchAdapterError(RuntimeError):
    pass

class ProviderUnavailable(SearchAdapterError):
    pass

def _env_key(name: str) -> str | None:
    value = os.environ.get(name)
    return value.strip() if value and value.strip() else None

def _request_type(request: object) -> str:
    value = getattr(request, "request_type", "")
    return getattr(value, "value", str(value))

def _scope(request: object) -> object | None:
    return getattr(request, "time_scope", None)

def _cutoff(request: object):
    return getattr(request, "information_cutoff", None)

def _source_from_url(url: str) -> str | None:
    try:
        return urlparse(url).netloc or None
    except Exception:
        return None

class SearchAdapter(ABC):
    name: str

    @property
    @abstractmethod
    def configured(self) -> bool: ...

    @abstractmethod
    def search(self, *, request: object, query: str, limit: int) -> ProviderResponse: ...

@dataclass
class AskNewsAdapter(SearchAdapter):
    api_key: str | None = None
    transport: HttpTransport | None = None
    base_url: str = "https://api.asknews.app"
    timeout: float = 30.0
    name: str = "asknews"

    @property
    def configured(self) -> bool:
        return bool(self.api_key or _env_key("ASKNEWS_API_KEY"))

    def search(self, *, request: object, query: str, limit: int) -> ProviderResponse:
        key = self.api_key or _env_key("ASKNEWS_API_KEY")
        if not key:
            raise ProviderUnavailable("AskNews credentials are not configured")
        transport = self.transport or StdlibHttpTransport()
        params: dict[str, Any] = {
            "query": query,
            "n_articles": max(1, min(int(limit), 100)),
            "return_type": "dicts",
            "method": "both",
            "podcasts": "none",
        }
        scope = _scope(request)
        start = getattr(scope, "publication_time_start", None) if scope else None
        end = getattr(scope, "publication_time_end", None) if scope else None
        cutoff = _cutoff(request)
        if getattr(request, "strict_temporal_cutoff", False) and cutoff is not None:
            end = min(filter(None, (end, cutoff)), default=cutoff)
        if start is not None:
            params["start_timestamp"] = int(start.timestamp())
        if end is not None:
            params["end_timestamp"] = int(end.timestamp())
        if _request_type(request) in {"historical_reference_class", "strict_cutoff_backtest"}:
            params["historical"] = True

        started = time.perf_counter()
        payload = transport.request(
            method="GET",
            url=self.base_url.rstrip("/") + "/v1/news/search",
            headers={"Authorization": f"Bearer {key}"},
            query=params,
            timeout=self.timeout,
        )
        latency = (time.perf_counter() - started) * 1000
        raw_items = (
            payload.get("as_dicts")
            or payload.get("articles")
            or payload.get("results")
            or payload.get("data")
            or []
        )
        results: list[SearchResult] = []
        retrieved = utcnow()
        for rank, item in enumerate(raw_items[:limit], start=1):
            if not isinstance(item, Mapping):
                continue
            title = str(item.get("title") or item.get("headline") or item.get("summary") or "Untitled")
            url = str(item.get("article_url") or item.get("url") or item.get("link") or "")
            if not url:
                continue
            source = item.get("source_name") or item.get("source") or item.get("domain") or _source_from_url(url)
            publication = parse_datetime(
                item.get("pub_date")
                or item.get("published_at")
                or item.get("publication_date")
                or item.get("published")
                or item.get("date")
            )
            event_time = parse_datetime(item.get("event_time") or item.get("event_date"))
            snippet = item.get("summary") or item.get("snippet") or item.get("description")
            content = item.get("content") or item.get("body") or item.get("article")
            score = item.get("similarity_score") or item.get("score")
            result = SearchResult(
                result_id=SearchResult.stable_id(self.name, url, title),
                provider=self.name,
                query=query,
                title=title,
                url=url,
                source=str(source) if source is not None else None,
                author=_first_text(item.get("author"), item.get("authors")),
                publication_time=publication,
                retrieval_time=retrieved,
                event_time=event_time,
                language=_first_text(item.get("language"), item.get("lang")),
                geography=_first_text(item.get("country"), item.get("geography"), item.get("location")),
                snippet=str(snippet) if snippet is not None else None,
                content=str(content) if content is not None else None,
                provider_rank=rank,
                provider_score=float(score) if isinstance(score, (int, float)) else None,
                raw_metadata_reference=_first_text(item.get("article_id"), item.get("id"), item.get("uuid")),
                raw_metadata={k: v for k, v in item.items() if k not in {"content", "body", "article"}},
            )
            result.validate()
            results.append(result)
        credits = _number(payload.get("credits") or payload.get("cost") or (payload.get("usage") or {}).get("credits"))
        return ProviderResponse(
            provider=self.name,
            query=query,
            results=tuple(results),
            latency_ms=latency,
            cost_credits=credits,
            request_reference=_first_text(payload.get("request_id"), payload.get("id")),
        )

@dataclass
class TavilyAdapter(SearchAdapter):
    api_key: str | None = None
    transport: HttpTransport | None = None
    endpoint: str = "https://api.tavily.com/search"
    timeout: float = 30.0
    name: str = "tavily"

    @property
    def configured(self) -> bool:
        return bool(self.api_key or _env_key("TAVILY_API_KEY"))

    def search(self, *, request: object, query: str, limit: int) -> ProviderResponse:
        key = self.api_key or _env_key("TAVILY_API_KEY")
        if not key:
            raise ProviderUnavailable("Tavily credentials are not configured")
        transport = self.transport or StdlibHttpTransport()
        scope = _scope(request)
        start = getattr(scope, "publication_time_start", None) if scope else None
        end = getattr(scope, "publication_time_end", None) if scope else None
        cutoff = _cutoff(request)
        if getattr(request, "strict_temporal_cutoff", False) and cutoff is not None:
            end = min(filter(None, (end, cutoff)), default=cutoff)

        topic = "news" if _request_type(request) == "current_evidence" else "general"
        body: dict[str, Any] = {
            "query": query,
            "search_depth": "basic",
            "max_results": max(1, min(int(limit), 20)),
            "topic": topic,
            "include_published_date": True,
            "filter_by_published_date": bool(start or end),
            "include_answer": False,
            "include_raw_content": True,
            "include_usage": True,
        }
        if start is not None:
            body["start_date"] = start.date().isoformat()
        if end is not None:
            body["end_date"] = end.date().isoformat()

        started = time.perf_counter()
        payload = transport.request(
            method="POST",
            url=self.endpoint,
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            json_body=body,
            timeout=self.timeout,
        )
        latency = (time.perf_counter() - started) * 1000
        raw_items = payload.get("results") or []
        results: list[SearchResult] = []
        retrieved = utcnow()
        for rank, item in enumerate(raw_items[:limit], start=1):
            if not isinstance(item, Mapping):
                continue
            title = str(item.get("title") or "Untitled")
            url = str(item.get("url") or "")
            if not url:
                continue
            score = item.get("score")
            result = SearchResult(
                result_id=SearchResult.stable_id(self.name, url, title),
                provider=self.name,
                query=query,
                title=title,
                url=url,
                source=_first_text(item.get("source"), _source_from_url(url)),
                publication_time=parse_datetime(item.get("published_date") or item.get("published_at")),
                retrieval_time=retrieved,
                language=_first_text(item.get("language")),
                geography=_first_text(item.get("country"), item.get("geography")),
                snippet=_first_text(item.get("content")),
                content=_first_text(item.get("raw_content"), item.get("content")),
                provider_rank=rank,
                provider_score=float(score) if isinstance(score, (int, float)) else None,
                raw_metadata_reference=_first_text(item.get("id")),
                raw_metadata={k: v for k, v in item.items() if k not in {"raw_content"}},
            )
            result.validate()
            results.append(result)
        usage = payload.get("usage") or {}
        credits = _number(usage.get("credits") if isinstance(usage, Mapping) else None)
        return ProviderResponse(
            provider=self.name,
            query=query,
            results=tuple(results),
            latency_ms=latency,
            cost_credits=credits,
            request_reference=_first_text(payload.get("request_id")),
        )

@dataclass
class MockSearchAdapter(SearchAdapter):
    name: str
    responses: Sequence[Sequence[SearchResult]] = ()
    fail_on_calls: frozenset[int] = frozenset()
    configured_state: bool = True

    def __post_init__(self):
        self.calls = 0

    @property
    def configured(self) -> bool:
        return self.configured_state

    def search(self, *, request: object, query: str, limit: int) -> ProviderResponse:
        self.calls += 1
        if self.calls in self.fail_on_calls:
            raise SearchAdapterError(f"{self.name} simulated provider failure")
        idx = min(self.calls - 1, max(len(self.responses) - 1, 0))
        items = list(self.responses[idx]) if self.responses else []
        normalized = tuple(items[:limit])
        return ProviderResponse(self.name, query, normalized, latency_ms=5.0)

def _first_text(*values):
    for value in values:
        if isinstance(value, str) and value.strip():
            return value.strip()
        if isinstance(value, Sequence) and not isinstance(value, (str, bytes)) and value:
            first = value[0]
            if isinstance(first, str) and first.strip():
                return first.strip()
    return None

def _number(value):
    try:
        return float(value) if value is not None else None
    except (TypeError, ValueError):
        return None
