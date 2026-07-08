from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Feature:
  id: str
  name: str
  packages: tuple[str, ...] = field(default_factory=tuple)
  commands: tuple[str, ...] = field(default_factory=tuple)
  configs: tuple[str, ...] = field(default_factory=tuple)
  requires: tuple[str, ...] = field(default_factory=tuple)

