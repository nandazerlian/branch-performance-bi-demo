r"""Run full clean-room branch-performance-bi-demo pipeline."""

from __future__ import annotations

import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent / "src"
sys.path.insert(0, str(SRC))

import branch_bi_engine  # noqa: E402
import build_dashboard  # noqa: E402


def main() -> int:
    branch_bi_engine.run()
    build_dashboard.build()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
