from __future__ import annotations
from typing import Protocol, Sequence

class HistoricalContextBackend(Protocol):
    """Future local/Graphiti-style time-aware context backend."""
    def context_for(self, request: object) -> Sequence[object]: ...

class ExperienceMemoryBackend(Protocol):
    """Future local/Hindsight-style forecasting experience backend."""
    def cases_for(self, request: object) -> Sequence[object]: ...
