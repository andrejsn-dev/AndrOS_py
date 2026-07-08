from __future__ import annotations

from pathlib import Path

from omarchy.core.config import load_toml
from omarchy.features.model import Feature


def load_feature(path: Path) -> Feature:
  data = load_toml(path)
  feature = data["feature"]
  return Feature(
    id=feature["id"],
    name=feature["name"],
    packages=tuple(feature.get("packages", [])),
    commands=tuple(feature.get("commands", [])),
    configs=tuple(feature.get("configs", [])),
    requires=tuple(feature.get("requires", [])),
  )

