from __future__ import annotations
from dataclasses import dataclass, field
from typing import Callable, Protocol, Sequence

from .search_adapters import SearchAdapter

class ToolRouter(Protocol):
    def route(self, *, request: object, adapters: dict[str, SearchAdapter]) -> tuple[str, ...]: ...

def _value(value) -> str:
    return getattr(value, "value", str(value))

def _families(request: object) -> set[str]:
    return {str(x).lower() for x in getattr(request, "desired_source_families", ())}

@dataclass
class NativeToolRouter:
    """Operational provider routing only; no epistemic weighting."""

    def route(self, *, request: object, adapters: dict[str, SearchAdapter]) -> tuple[str, ...]:
        available = {name for name, adapter in adapters.items() if adapter.configured}
        if not available:
            return ()
        request_type = _value(getattr(request, "request_type", ""))
        search_mode = _value(getattr(request, "search_mode", ""))
        profile = str(getattr(request, "domain_profile_id", "") or "").lower()
        families = _families(request)

        asknews_first = (
            request_type == "current_evidence"
            or profile in {"geopolitics", "russia_ukraine", "iran", "current_affairs"}
            or search_mode == "monitoring_followup"
            or "credible journalism" in families
            or "osint" in families
        )
        tavily_first = (
            request_type in {"resolver_lookup", "historical_reference_class", "strict_cutoff_backtest"}
            or search_mode in {"resolver_lookup", "historical_reference", "broad_mapping"}
            or profile in {"macroeconomics", "politics_institutions", "ai_regulation", "technology_general"}
            or bool(families & {"official / primary", "legal / regulatory", "official statistics", "company filing", "academic"})
        )
        if asknews_first and not tavily_first:
            preferred = ["asknews", "tavily"]
        elif tavily_first and not asknews_first:
            preferred = ["tavily", "asknews"]
        elif asknews_first and tavily_first:
            preferred = ["asknews", "tavily"] if request_type == "current_evidence" else ["tavily", "asknews"]
        else:
            preferred = ["tavily", "asknews"]

        ordered = [name for name in preferred if name in available]
        ordered.extend(sorted(available - set(ordered)))
        return tuple(ordered)

@dataclass
class JevToolRouter:
    """Experimental adapter-order hook. Baseline remains fully functional without JEV."""

    selector: Callable[[object, tuple[str, ...]], Sequence[str]] | None = None
    baseline: ToolRouter = field(default_factory=NativeToolRouter)

    def route(self, *, request: object, adapters: dict[str, SearchAdapter]) -> tuple[str, ...]:
        baseline_order = self.baseline.route(request=request, adapters=adapters)
        if self.selector is None:
            return baseline_order
        proposed = tuple(self.selector(request, baseline_order))
        allowed = set(baseline_order)
        if any(name not in allowed for name in proposed):
            raise ValueError("JEV router selected an unavailable provider")
        return proposed or baseline_order
