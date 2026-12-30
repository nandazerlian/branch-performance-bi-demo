r"""Deterministic synthetic data engine for NSFT Management & Branch Performance BI.

100% clean-room synthetic data:
  - Entity: PT Nusantara Sejahtera Fiktif Tbk (NSFT)
  - Scope: 5 Regionals x 15 Branches x 12 Months (Jan-Des 2026)
  - Zero real corporate names, zero real branch data, zero external dependencies.

Outputs:
  - output/branch_bi_mart.json
  - output/MANAGEMENT_SUMMARY.md
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "output"

MONTHS = [
    "Jan", "Feb", "Mar", "Apr", "Mei", "Jun",
    "Jul", "Agu", "Sep", "Okt", "Nov", "Des",
]
SEASONALITY = [0.89, 0.91, 0.97, 0.96, 1.00, 1.03, 0.99, 1.02, 1.04, 1.05, 1.06, 1.08]

REGIONALS: list[dict[str, Any]] = [
    {
        "code": "REG-01",
        "name": "Jabodetabek",
        "branches": [
            ("CBG-01", "Jakarta Selatan", 42.0, 1.062, 0.635, 1.45),
            ("CBG-02", "Tangerang Kota", 34.0, 1.034, 0.648, 1.85),
            ("CBG-03", "Bekasi Timur", 31.0, 0.988, 0.662, 2.65),
        ],
    },
    {
        "code": "REG-02",
        "name": "Jawa Barat",
        "branches": [
            ("CBG-04", "Bandung Utara", 29.0, 1.045, 0.642, 1.72),
            ("CBG-05", "Bogor Kota", 23.0, 0.971, 0.674, 2.95),
            ("CBG-06", "Cirebon", 18.0, 0.922, 0.708, 4.12),
        ],
    },
    {
        "code": "REG-03",
        "name": "Jawa Tengah",
        "branches": [
            ("CBG-07", "Semarang Tengah", 26.0, 1.028, 0.651, 2.15),
            ("CBG-08", "Yogyakarta", 24.0, 1.012, 0.658, 2.28),
            ("CBG-09", "Solo Baru", 19.0, 0.964, 0.681, 3.18),
        ],
    },
    {
        "code": "REG-04",
        "name": "Jawa Timur",
        "branches": [
            ("CBG-10", "Surabaya Pusat", 36.0, 1.051, 0.638, 1.62),
            ("CBG-11", "Malang", 21.0, 0.996, 0.664, 2.48),
            ("CBG-12", "Sidoarjo", 20.0, 0.941, 0.695, 3.74),
        ],
    },
    {
        "code": "REG-05",
        "name": "Sumatera",
        "branches": [
            ("CBG-13", "Medan Kota", 27.0, 1.018, 0.655, 2.32),
            ("CBG-14", "Palembang", 21.0, 0.934, 0.702, 3.88),
            ("CBG-15", "Pekanbaru", 19.0, 0.979, 0.671, 2.86),
        ],
    },
]


def classify_status(achievement_pct: float, par30_pct: float) -> str:
    if achievement_pct >= 102.0 and par30_pct <= 2.5:
        return "Top Performer"
    if achievement_pct < 95.0 or par30_pct > 3.5:
        return "Watchlist"
    return "On Track"


def _r2(val: float) -> float:
    return round(val + 1e-12, 2)


def generate_mart(seed: int = 20261230) -> dict[str, Any]:
    rng = random.Random(seed)
    monthly_records: list[dict[str, Any]] = []

    for reg in REGIONALS:
        for b_code, b_name, base_monthly_target, achv_bias, opex_ratio_base, par_base in reg["branches"]:
            for m_idx, month_label in enumerate(MONTHS):
                season = SEASONALITY[m_idx]
                target_rev = _r2(base_monthly_target * season)
                noise = rng.uniform(-0.022, 0.022)
                actual_rev = _r2(target_rev * (achv_bias + noise))
                opex_ratio = opex_ratio_base + rng.uniform(-0.015, 0.015)
                opex = _r2(actual_rev * opex_ratio)
                operating_profit = _r2(actual_rev - opex)
                margin_pct = _r2((operating_profit / actual_rev) * 100.0 if actual_rev else 0.0)
                par30_pct = _r2(max(0.8, par_base + rng.uniform(-0.28, 0.28)))
                collectibility_pct = _r2(100.0 - par30_pct)
                achievement_pct = _r2((actual_rev / target_rev) * 100.0 if target_rev else 0.0)

                monthly_records.append({
                    "month_idx": m_idx + 1,
                    "month": month_label,
                    "quarter": f"Q{(m_idx // 3) + 1}",
                    "regional_code": reg["code"],
                    "regional_name": reg["name"],
                    "branch_code": b_code,
                    "branch_name": b_name,
                    "target_rev": target_rev,
                    "actual_rev": actual_rev,
                    "opex": opex,
                    "operating_profit": operating_profit,
                    "margin_pct": margin_pct,
                    "achievement_pct": achievement_pct,
                    "par30_pct": par30_pct,
                    "collectibility_pct": collectibility_pct,
                })

    # Aggregate 3 tiers: Branch FY -> Regional FY -> Management FY, plus monthly checks
    regional_map: dict[str, dict[str, Any]] = {}
    branch_map: dict[str, dict[str, Any]] = {}
    monthly_mgmt: list[dict[str, Any]] = []

    for r in monthly_records:
        bc = r["branch_code"]
        rc = r["regional_code"]
        if bc not in branch_map:
            branch_map[bc] = {
                "branch_code": bc,
                "branch_name": r["branch_name"],
                "regional_code": rc,
                "regional_name": r["regional_name"],
                "target_rev": 0.0,
                "actual_rev": 0.0,
                "opex": 0.0,
                "operating_profit": 0.0,
                "par30_sum": 0.0,
                "months": 0,
            }
        b = branch_map[bc]
        b["target_rev"] = _r2(b["target_rev"] + r["target_rev"])
        b["actual_rev"] = _r2(b["actual_rev"] + r["actual_rev"])
        b["opex"] = _r2(b["opex"] + r["opex"])
        b["operating_profit"] = _r2(b["operating_profit"] + r["operating_profit"])
        b["par30_sum"] += r["par30_pct"]
        b["months"] += 1

        if rc not in regional_map:
            regional_map[rc] = {
                "regional_code": rc,
                "regional_name": r["regional_name"],
                "target_rev": 0.0,
                "actual_rev": 0.0,
                "opex": 0.0,
                "operating_profit": 0.0,
                "par30_weighted": 0.0,
                "branch_count": 0,
            }
        rg = regional_map[rc]
        rg["target_rev"] = _r2(rg["target_rev"] + r["target_rev"])
        rg["actual_rev"] = _r2(rg["actual_rev"] + r["actual_rev"])
        rg["opex"] = _r2(rg["opex"] + r["opex"])
        rg["operating_profit"] = _r2(rg["operating_profit"] + r["operating_profit"])
        rg["par30_weighted"] += r["par30_pct"] * r["actual_rev"]

    branches_fy: list[dict[str, Any]] = []
    for bc in sorted(branch_map):
        b = branch_map[bc]
        achv = _r2((b["actual_rev"] / b["target_rev"]) * 100.0)
        margin = _r2((b["operating_profit"] / b["actual_rev"]) * 100.0)
        par30 = _r2(b["par30_sum"] / b["months"])
        status = classify_status(achv, par30)
        branches_fy.append({
            "branch_code": b["branch_code"],
            "branch_name": b["branch_name"],
            "regional_code": b["regional_code"],
            "regional_name": b["regional_name"],
            "target_rev": b["target_rev"],
            "actual_rev": b["actual_rev"],
            "opex": b["opex"],
            "operating_profit": b["operating_profit"],
            "gap_rev": _r2(b["actual_rev"] - b["target_rev"]),
            "achievement_pct": achv,
            "margin_pct": margin,
            "par30_pct": par30,
            "collectibility_pct": _r2(100.0 - par30),
            "status": status,
        })

    regionals_fy: list[dict[str, Any]] = []
    for rc in sorted(regional_map):
        rg = regional_map[rc]
        b_cnt = sum(1 for x in branches_fy if x["regional_code"] == rc)
        achv = _r2((rg["actual_rev"] / rg["target_rev"]) * 100.0)
        margin = _r2((rg["operating_profit"] / rg["actual_rev"]) * 100.0)
        par30 = _r2(rg["par30_weighted"] / rg["actual_rev"])
        regionals_fy.append({
            "regional_code": rc,
            "regional_name": rg["regional_name"],
            "branch_count": b_cnt,
            "target_rev": rg["target_rev"],
            "actual_rev": rg["actual_rev"],
            "opex": rg["opex"],
            "operating_profit": rg["operating_profit"],
            "gap_rev": _r2(rg["actual_rev"] - rg["target_rev"]),
            "achievement_pct": achv,
            "margin_pct": margin,
            "par30_pct": par30,
            "collectibility_pct": _r2(100.0 - par30),
        })

    mgmt_target = _r2(sum(x["target_rev"] for x in regionals_fy))
    mgmt_actual = _r2(sum(x["actual_rev"] for x in regionals_fy))
    mgmt_opex = _r2(sum(x["opex"] for x in regionals_fy))
    mgmt_profit = _r2(sum(x["operating_profit"] for x in regionals_fy))
    mgmt_par30 = _r2(
        sum(r["par30_pct"] * r["actual_rev"] for r in monthly_records) / mgmt_actual
    )

    # Monthly management rollup & checks
    max_abs_diff = 0.0
    monthly_checks: list[dict[str, Any]] = []
    for m_idx, month_label in enumerate(MONTHS, start=1):
        m_rows = [r for r in monthly_records if r["month_idx"] == m_idx]
        reg_sums = {}
        for r in m_rows:
            rc = r["regional_code"]
            if rc not in reg_sums:
                reg_sums[rc] = [0.0, 0.0, 0.0]
            reg_sums[rc][0] = _r2(reg_sums[rc][0] + r["target_rev"])
            reg_sums[rc][1] = _r2(reg_sums[rc][1] + r["actual_rev"])
            reg_sums[rc][2] = _r2(reg_sums[rc][2] + r["operating_profit"])

        t_b = _r2(sum(r["target_rev"] for r in m_rows))
        a_b = _r2(sum(r["actual_rev"] for r in m_rows))
        p_b = _r2(sum(r["operating_profit"] for r in m_rows))
        t_r = _r2(sum(v[0] for v in reg_sums.values()))
        a_r = _r2(sum(v[1] for v in reg_sums.values()))
        p_r = _r2(sum(v[2] for v in reg_sums.values()))

        diffs = [abs(t_b - t_r), abs(a_b - a_r), abs(p_b - p_r)]
        m_max = round(max(diffs), 6)
        max_abs_diff = max(max_abs_diff, m_max)
        monthly_checks.append({"month": month_label, "max_abs_diff": m_max})

        m_par30 = _r2(sum(r["par30_pct"] * r["actual_rev"] for r in m_rows) / a_b)
        monthly_mgmt.append({
            "month_idx": m_idx,
            "month": month_label,
            "quarter": f"Q{((m_idx - 1) // 3) + 1}",
            "target_rev": t_b,
            "actual_rev": a_b,
            "opex": _r2(sum(r["opex"] for r in m_rows)),
            "operating_profit": p_b,
            "achievement_pct": _r2((a_b / t_b) * 100.0),
            "margin_pct": _r2((p_b / a_b) * 100.0),
            "par30_pct": m_par30,
        })

    # FY 3-tier reconciliation diffs
    sum_b_target = _r2(sum(x["target_rev"] for x in branches_fy))
    sum_b_actual = _r2(sum(x["actual_rev"] for x in branches_fy))
    sum_b_profit = _r2(sum(x["operating_profit"] for x in branches_fy))
    sum_r_target = _r2(sum(x["target_rev"] for x in regionals_fy))
    sum_r_actual = _r2(sum(x["actual_rev"] for x in regionals_fy))
    sum_r_profit = _r2(sum(x["operating_profit"] for x in regionals_fy))

    recon = {
        "branch_vs_regional_target_diff": _r2(sum_b_target - sum_r_target),
        "branch_vs_regional_actual_diff": _r2(sum_b_actual - sum_r_actual),
        "branch_vs_regional_profit_diff": _r2(sum_b_profit - sum_r_profit),
        "regional_vs_mgmt_target_diff": _r2(sum_r_target - mgmt_target),
        "regional_vs_mgmt_actual_diff": _r2(sum_r_actual - mgmt_actual),
        "regional_vs_mgmt_profit_diff": _r2(sum_r_profit - mgmt_profit),
        "monthly_max_abs_diff": max_abs_diff,
    }
    overall_max = max(abs(v) for v in recon.values())
    assert math.isclose(overall_max, 0.0, abs_tol=1e-6), f"Reconciliation failed: {recon}"
    recon["max_abs_diff"] = 0.0
    recon["status"] = "PASS"
    recon["monthly_checks"] = monthly_checks

    status_counts = {
        "Top Performer": sum(1 for x in branches_fy if x["status"] == "Top Performer"),
        "On Track": sum(1 for x in branches_fy if x["status"] == "On Track"),
        "Watchlist": sum(1 for x in branches_fy if x["status"] == "Watchlist"),
    }

    return {
        "entity": "PT Nusantara Sejahtera Fiktif Tbk (NSFT)",
        "period": "FY 2026 (Jan - Des 2026)",
        "currency_unit": "Rp Miliar",
        "disclaimer": "100% data sintetis fiktif untuk demonstrasi portofolio BI. Bukan data perusahaan nyata.",
        "management_fy": {
            "target_rev": mgmt_target,
            "actual_rev": mgmt_actual,
            "gap_rev": _r2(mgmt_actual - mgmt_target),
            "opex": mgmt_opex,
            "operating_profit": mgmt_profit,
            "achievement_pct": _r2((mgmt_actual / mgmt_target) * 100.0),
            "margin_pct": _r2((mgmt_profit / mgmt_actual) * 100.0),
            "par30_pct": mgmt_par30,
            "collectibility_pct": _r2(100.0 - mgmt_par30),
            "status_counts": status_counts,
            "regional_count": len(regionals_fy),
            "branch_count": len(branches_fy),
        },
        "reconciliation": recon,
        "regionals_fy": regionals_fy,
        "branches_fy": branches_fy,
        "monthly_management": monthly_mgmt,
        "monthly_records": monthly_records,
    }


def write_outputs(mart: dict[str, Any], out_dir: Path = OUTPUT_DIR) -> tuple[Path, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    mart_path = out_dir / "branch_bi_mart.json"
    mart_path.write_text(json.dumps(mart, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    mf = mart["management_fy"]
    rc = mart["reconciliation"]
    top3 = sorted(mart["branches_fy"], key=lambda x: x["achievement_pct"], reverse=True)[:3]
    watch = sorted(
        [x for x in mart["branches_fy"] if x["status"] == "Watchlist"],
        key=lambda x: x["achievement_pct"],
    )

    lines = [
        "# Ringkasan Manajemen & Monitoring Cabang (NSFT FY 2026)",
        "",
        "> **100% Data Sintetis Fiktif** (`PT Nusantara Sejahtera Fiktif Tbk` / NSFT). Bukan data internal perusahaan nyata.",
        "",
        "## KPI Konsolidasi FY 2026",
        f"- **Target Pendapatan:** Rp {mf['target_rev']:,.2f} M",
        f"- **Realisasi Pendapatan:** Rp {mf['actual_rev']:,.2f} M ({mf['achievement_pct']:.2f}%)",
        f"- **Laba Operasi:** Rp {mf['operating_profit']:,.2f} M (Margin {mf['margin_pct']:.2f}%)",
        f"- **Kualitas Kolektibilitas:** {mf['collectibility_pct']:.2f}% lancar (PAR-30: {mf['par30_pct']:.2f}%)",
        f"- **Komposisi Cabang:** {mf['status_counts']['Top Performer']} Top Performer | {mf['status_counts']['On Track']} On Track | {mf['status_counts']['Watchlist']} Watchlist",
        f"- **Rekonsiliasi 3-Tier (15 Cabang = 5 Regional = Total):** `{rc['status']}` (`max_abs_diff={rc['max_abs_diff']:.4f}`)",
        "",
        "## Top 3 Cabang",
        "| Kode | Cabang | Regional | Realisasi (Rp M) | Pencapaian | Margin | PAR-30 |",
        "| :--- | :--- | :--- | ---: | ---: | ---: | ---: |",
    ]
    for b in top3:
        lines.append(
            f"| {b['branch_code']} | {b['branch_name']} | {b['regional_name']} | {b['actual_rev']:.2f} | {b['achievement_pct']:.2f}% | {b['margin_pct']:.2f}% | {b['par30_pct']:.2f}% |"
        )
    lines.extend([
        "",
        "## Watchlist Cabang",
        "| Kode | Cabang | Regional | Realisasi (Rp M) | Pencapaian | Margin | PAR-30 |",
        "| :--- | :--- | :--- | ---: | ---: | ---: | ---: |",
    ])
    for b in watch:
        lines.append(
            f"| {b['branch_code']} | {b['branch_name']} | {b['regional_name']} | {b['actual_rev']:.2f} | {b['achievement_pct']:.2f}% | {b['margin_pct']:.2f}% | {b['par30_pct']:.2f}% |"
        )

    summary_path = out_dir / "MANAGEMENT_SUMMARY.md"
    summary_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return mart_path, summary_path


def run() -> dict[str, Any]:
    mart = generate_mart()
    mart_path, summary_path = write_outputs(mart)
    print(f"[ENGINE] Wrote {mart_path} and {summary_path} | recon={mart['reconciliation']['status']}")
    return mart


if __name__ == "__main__":
    run()
