from __future__ import annotations

import subprocess
from collections.abc import Sequence


def run(command: Sequence[str], check: bool = False) -> subprocess.CompletedProcess[str]:
  return subprocess.run(
    list(command),
    check=check,
    text=True,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
  )

