from __future__ import annotations

from pathlib import Path

from omarchy.core import paths


def flag_path(name: str) -> Path:
  return paths.state_dir() / "toggles" / name


def is_enabled(name: str) -> bool:
  return flag_path(name).exists()


def set_enabled(name: str, enabled: bool) -> None:
  path = flag_path(name)
  path.parent.mkdir(parents=True, exist_ok=True)

  if enabled:
    path.touch()
  elif path.exists():
    path.unlink()

