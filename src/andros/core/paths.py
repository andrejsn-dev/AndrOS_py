from __future__ import annotations

import os
from pathlib import Path


def project_root() -> Path:
  return Path(os.environ.get("ANDROS_PROJECT", Path.cwd())).resolve()


def profile_path() -> Path:
  return project_root() / "defaults" / "profile.toml"


def defaults_dir() -> Path:
  return project_root() / "defaults"


def features_dir() -> Path:
  return defaults_dir() / "features"


def packages_dir() -> Path:
  return defaults_dir() / "packages"


def menus_dir() -> Path:
  return defaults_dir() / "menus"


def docs_dir() -> Path:
  return project_root() / "docs"


def config_dir() -> Path:
  return Path.home() / ".config" / "andros"


def state_dir() -> Path:
  return Path.home() / ".local" / "state" / "andros"


def cache_dir() -> Path:
  return Path.home() / ".cache" / "andros"
