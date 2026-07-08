from __future__ import annotations

import os
from pathlib import Path


def project_root() -> Path:
  return Path(os.environ.get("OMARCHY_PROJECT", Path.cwd())).resolve()


def profile_path() -> Path:
  return project_root() / "customization" / "profile.toml"


def customization_dir() -> Path:
  return project_root() / "customization"


def features_dir() -> Path:
  return customization_dir() / "features"


def packages_dir() -> Path:
  return customization_dir() / "packages"


def menus_dir() -> Path:
  return customization_dir() / "menus"


def project_docs_dir() -> Path:
  return project_root() / "project" / "docs"


def config_dir() -> Path:
  return Path.home() / ".config" / "omarchy"


def state_dir() -> Path:
  return Path.home() / ".local" / "state" / "omarchy"


def cache_dir() -> Path:
  return Path.home() / ".cache" / "omarchy"
