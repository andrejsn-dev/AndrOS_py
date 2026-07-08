from __future__ import annotations

import shutil
import time
from pathlib import Path


def copy_with_backup(source: Path, target: Path) -> Path | None:
  target.parent.mkdir(parents=True, exist_ok=True)
  backup = None

  if target.exists():
    backup = target.with_name(f"{target.name}.bak.{int(time.time())}")
    shutil.copy2(target, backup)

  shutil.copy2(source, target)
  return backup

