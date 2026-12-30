r"""Automated tests for branch-performance-bi-demo clean-room BI engine and outputs."""

from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import branch_bi_engine as engine  # noqa: E402


def test_three_tier_reconciliation_exact_zero() -> None:
    mart = engine.generate_mart()
    recon = mart["reconciliation"]
    assert recon["status"] == "PASS"
    assert math.isclose(recon["max_abs_diff"], 0.0, abs_tol=1e-6)
    for k in (
        "branch_vs_regional_target_diff",
        "branch_vs_regional_actual_diff",
        "branch_vs_regional_profit_diff",
        "regional_vs_mgmt_target_diff",
        "regional_vs_mgmt_actual_diff",
        "regional_vs_mgmt_profit_diff",
        "monthly_max_abs_diff",
    ):
        assert math.isclose(recon[k], 0.0, abs_tol=1e-6), f"{k}={recon[k]}"


def test_all_15_branches_and_5_regionals_present() -> None:
    mart = engine.generate_mart()
    assert len(mart["regionals_fy"]) == 5
    assert len(mart["branches_fy"]) == 15
    assert len(mart["monthly_management"]) == 12
    assert len(mart["monthly_records"]) == 15 * 12


def test_status_classification_and_watchlist_detection() -> None:
    assert engine.classify_status(104.0, 1.8) == "Top Performer"
    assert engine.classify_status(94.0, 2.0) == "Watchlist"
    assert engine.classify_status(103.0, 3.8) == "Watchlist"
    assert engine.classify_status(98.5, 2.4) == "On Track"

    mart = engine.generate_mart()
    sc = mart["management_fy"]["status_counts"]
    assert sc["Top Performer"] >= 3
    assert sc["Watchlist"] >= 2
    assert sum(sc.values()) == 15


def test_segment_breakdown_reconciles_to_each_branch_exact_zero() -> None:
    mart = engine.generate_mart()
    assert len(mart["branch_segments_fy"]) == 45
    assert len(mart["branch_segments_monthly"]) == 15 * 12 * 3
    assert math.isclose(mart["reconciliation"]["segment_vs_branch_max_abs_diff"], 0.0, abs_tol=1e-6)

    for b in mart["branches_fy"]:
        bc = b["branch_code"]
        fy_segs = [s for s in mart["branch_segments_fy"] if s["branch_code"] == bc]
        assert len(fy_segs) == 3
        for col in ("target_rev", "actual_rev", "opex", "operating_profit"):
            diff = abs(round(sum(s[col] for s in fy_segs), 2) - b[col])
            assert math.isclose(diff, 0.0, abs_tol=1e-6), f"{bc} FY {col} diff={diff}"

    for m in mart["monthly_records"]:
        bc, mi = m["branch_code"], m["month_idx"]
        m_segs = [
            s for s in mart["branch_segments_monthly"]
            if s["branch_code"] == bc and s["month_idx"] == mi
        ]
        assert len(m_segs) == 3
        for col in ("target_rev", "actual_rev", "opex", "operating_profit"):
            diff = abs(round(sum(s[col] for s in m_segs), 2) - m[col])
            assert math.isclose(diff, 0.0, abs_tol=1e-6), f"{bc} M{mi} {col} diff={diff}"


def test_generated_outputs_exist_and_zero_cdn() -> None:
    mart_file = ROOT / "output" / "branch_bi_mart.json"
    summary_file = ROOT / "output" / "MANAGEMENT_SUMMARY.md"
    index_file = ROOT / "index.html"
    web_file = ROOT / "web" / "branch_performance_bi.html"

    for p in (mart_file, summary_file, index_file, web_file):
        assert p.exists() and p.stat().st_size > 200, f"Missing or empty: {p}"

    data = json.loads(mart_file.read_text(encoding="utf-8"))
    assert data["reconciliation"]["status"] == "PASS"

    html = index_file.read_text(encoding="utf-8")
    assert not re.search(r'<script[^>]+src=["\']https?://|<link[^>]+href=["\']https?://', html, re.I)
    assert "NSFT Corporate BI" in html
