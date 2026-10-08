from __future__ import annotations
from dataclasses import dataclass, field

from .search_adapters import AskNewsAdapter, SearchAdapter, TavilyAdapter
from .search_config import load_project_env

@dataclass
class ProviderRegistry:
    adapters: dict[str, SearchAdapter] = field(default_factory=dict)

    def register(self, adapter: SearchAdapter) -> None:
        if adapter.name in self.adapters:
            raise ValueError(f"provider already registered: {adapter.name}")
        self.adapters[adapter.name] = adapter

    def available(self) -> tuple[str, ...]:
        return tuple(sorted(name for name, adapter in self.adapters.items() if adapter.configured))

def build_live_registry(*, load_env: bool = True, env_path: str = ".env") -> ProviderRegistry:
    if load_env:
        load_project_env(env_path)
    registry = ProviderRegistry()
    registry.register(AskNewsAdapter())
    registry.register(TavilyAdapter())
    return registry
