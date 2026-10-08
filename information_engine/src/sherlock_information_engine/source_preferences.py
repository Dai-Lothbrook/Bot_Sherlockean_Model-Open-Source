from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class SourcePreference:
    preferred_sources: tuple[str, ...] = ()
    preferred_families: tuple[str, ...] = ()
    notes: str | None = None

_PROFILE_PREFERENCES: dict[str, SourcePreference] = {
    "russia_ukraine": SourcePreference(
        preferred_sources=("ISW", "Reuters", "The Guardian"),
        preferred_families=("official / primary", "OSINT", "credible journalism"),
        notes="Soft recurrent-source hints only; discovery remains open.",
    ),
    "geopolitics": SourcePreference(
        preferred_sources=("Reuters",),
        preferred_families=("official / primary", "credible journalism", "OSINT"),
    ),
    "politics_institutions": SourcePreference(
        preferred_families=("official / primary", "legal / regulatory", "credible journalism"),
    ),
    "macroeconomics": SourcePreference(
        preferred_families=("official statistics", "official / primary", "academic"),
    ),
    "ai_regulation": SourcePreference(
        preferred_families=("legal / regulatory", "official / primary", "academic", "specialist analysis"),
    ),
}

def preferences_for(profile_id: str | None) -> SourcePreference:
    if not profile_id:
        return SourcePreference()
    return _PROFILE_PREFERENCES.get(profile_id.lower(), SourcePreference())
