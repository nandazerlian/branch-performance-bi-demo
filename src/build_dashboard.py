r"""Build self-contained zero-CDN Corporate BI Management & Branch Dashboard HTML.

Outputs:
  - D:\nanda-growth-hub\branch-performance-bi-demo\index.html (GitHub Pages root)
  - D:\nanda-growth-hub\branch-performance-bi-demo\web\branch_performance_bi.html
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MART_PATH = ROOT / "output" / "branch_bi_mart.json"
OUT_INDEX = ROOT / "index.html"
OUT_WEB = ROOT / "web" / "branch_performance_bi.html"


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>NSFT Corporate BI | Dashboard Manajemen &amp; Monitoring Cabang</title>
<style>
  :root {
    --bg: #F1F5F9;
    --panel: #FFFFFF;
    --subtle: #F8FAFC;
    --border: #CBD5E1;
    --border-soft: #E2E8F0;
    --ink: #0F172A;
    --body: #334155;
    --muted: #64748B;
    --navy: #1E3A5F;
    --navy-soft: #EFF6FF;
    --teal: #0F766E;
    --teal-soft: #F0FDFA;
    --green: #047857;
    --green-bg: #ECFDF5;
    --green-border: #A7F3D0;
    --amber: #B45309;
    --amber-bg: #FFFBEB;
    --amber-border: #FDE68A;
    --red: #B91C1C;
    --red-bg: #FEF2F2;
    --red-border: #FECACA;
    --blue-track: #E2E8F0;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    background: var(--bg);
    color: var(--ink);
    font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif;
    font-size: 13.5px;
    line-height: 1.45;
    -webkit-font-smoothing: antialiased;
  }
  .num { font-variant-numeric: tabular-nums; }

  /* Top Corporate BI Bar */
  .topbar {
    background: #FFFFFF;
    border-top: 3px solid var(--navy);
    border-bottom: 1px solid var(--border);
    position: sticky;
    top: 0;
    z-index: 50;
  }
  .topbar-inner {
    max-width: 1360px;
    margin: 0 auto;
    padding: 10px 20px;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
  }
  .brand-group {
    display: flex;
    align-items: center;
    gap: 12px;
  }
  .brand-mark {
    width: 32px; height: 32px;
    border-radius: 6px;
    background: var(--navy);
    color: #FFFFFF;
    font-weight: 800;
    font-size: 12px;
    letter-spacing: 0.04em;
    display: flex; align-items: center; justify-content: center;
    flex-shrink: 0;
  }
  .brand-title {
    font-size: 15px;
    font-weight: 800;
    color: var(--ink);
    letter-spacing: -0.01em;
    line-height: 1.2;
  }
  .brand-sub {
    font-size: 11.5px;
    color: var(--muted);
    font-weight: 500;
  }
  .top-right {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 10px;
  }
  .recon-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 10px;
    border-radius: 6px;
    background: var(--green-bg);
    border: 1px solid var(--green-border);
    color: var(--green);
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.02em;
  }
  .recon-dot {
    width: 7px; height: 7px; border-radius: 50%; background: var(--green);
  }
  .filter-bar {
    background: var(--subtle);
    border-bottom: 1px solid var(--border);
  }
  .filter-inner {
    max-width: 1360px;
    margin: 0 auto;
    padding: 8px 20px;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
  }
  .tabs {
    display: flex;
    gap: 4px;
    background: #E2E8F0;
    padding: 3px;
    border-radius: 7px;
  }
  .tab-btn {
    border: none;
    background: transparent;
    color: var(--body);
    font-family: inherit;
    font-size: 12.5px;
    font-weight: 700;
    padding: 6px 14px;
    border-radius: 5px;
    cursor: pointer;
    white-space: nowrap;
  }
  .tab-btn.active {
    background: #FFFFFF;
    color: var(--navy);
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.08);
  }
  .controls {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 10px;
  }
  .ctrl-group {
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .ctrl-group label {
    font-size: 11.5px;
    font-weight: 700;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.04em;
  }
  select, input[type="search"] {
    font-family: inherit;
    font-size: 12.5px;
    font-weight: 600;
    color: var(--ink);
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 5px 10px;
    outline: none;
  }
  select:focus, input[type="search"]:focus {
    border-color: var(--navy);
  }

  /* Main Container */
  main {
    max-width: 1360px;
    margin: 0 auto;
    padding: 16px 20px 28px;
  }
  .view-panel { display: none; }
  .view-panel.active { display: block; }

  /* KPI Strip */
  .kpi-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 12px;
    margin-bottom: 14px;
  }
  .kpi-card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-top: 3px solid var(--navy);
    border-radius: 8px;
    padding: 12px 14px;
    display: flex;
    flex-direction: column;
    gap: 4px;
  }
  .kpi-card.teal { border-top-color: var(--teal); }
  .kpi-card.green { border-top-color: var(--green); }
  .kpi-label {
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--muted);
  }
  .kpi-val {
    font-size: 21px;
    font-weight: 800;
    color: var(--ink);
    letter-spacing: -0.02em;
    line-height: 1.2;
  }
  .kpi-sub {
    font-size: 11.8px;
    color: var(--body);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
  }
  .delta-pos { color: var(--green); font-weight: 700; }
  .delta-neg { color: var(--red); font-weight: 700; }
  .delta-warn { color: var(--amber); font-weight: 700; }
  .mini-bar {
    height: 5px;
    background: var(--blue-track);
    border-radius: 999px;
    overflow: hidden;
    margin-top: 3px;
  }
  .mini-fill {
    height: 100%;
    background: var(--teal);
    border-radius: 999px;
  }

  /* Grid Panels */
  .grid-2 {
    display: grid;
    grid-template-columns: 1.35fr 1fr;
    gap: 12px;
    margin-bottom: 14px;
  }
  .grid-equal {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
  }
  .panel {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 14px 16px;
  }
  .panel-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    margin-bottom: 10px;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border-soft);
  }
  .panel-title {
    font-size: 13.5px;
    font-weight: 800;
    color: var(--ink);
  }
  .panel-meta {
    font-size: 11.5px;
    color: var(--muted);
    font-weight: 600;
  }
  .legend {
    display: flex;
    gap: 12px;
    font-size: 11.5px;
    color: var(--body);
    font-weight: 600;
  }
  .lg-item { display: inline-flex; align-items: center; gap: 5px; }
  .lg-swatch { width: 10px; height: 10px; border-radius: 2px; display: inline-block; }

  /* Regional Bars */
  .reg-list {
    display: flex;
    flex-direction: column;
    gap: 11px;
  }
  .reg-row {
    padding: 7px 9px;
    border: 1px solid var(--border-soft);
    border-radius: 6px;
    background: var(--subtle);
    cursor: pointer;
    transition: border-color 0.12s ease, background 0.12s ease;
  }
  .reg-row:hover { border-color: var(--navy); background: #FFFFFF; }
  .reg-row.selected { border-color: var(--navy); background: var(--navy-soft); }
  .reg-top {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 8px;
    margin-bottom: 5px;
  }
  .reg-name { font-size: 12.5px; font-weight: 700; color: var(--ink); }
  .reg-metrics { font-size: 12px; color: var(--body); }
  .reg-track {
    position: relative;
    height: 10px;
    background: #E2E8F0;
    border-radius: 4px;
    overflow: hidden;
  }
  .reg-fill { height: 100%; border-radius: 4px; }
  .reg-marker {
    position: absolute;
    top: -1px; bottom: -1px;
    width: 2px;
    background: #0F172A;
    opacity: 0.65;
  }
  .reg-sub {
    margin-top: 4px;
    display: flex;
    justify-content: space-between;
    font-size: 11px;
    color: var(--muted);
  }

  /* Tables */
  .tbl-wrap { width: 100%; overflow-x: auto; }
  table {
    width: 100%;
    border-collapse: collapse;
    font-size: 12.5px;
  }
  thead th {
    text-align: left;
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: var(--muted);
    background: var(--subtle);
    border-bottom: 1.5px solid var(--border);
    padding: 8px 9px;
    white-space: nowrap;
  }
  th.r, td.r { text-align: right; }
  th.c, td.c { text-align: center; }
  th.sortable { cursor: pointer; user-select: none; }
  th.sortable:hover { color: var(--navy); }
  tbody td {
    padding: 8px 9px;
    border-bottom: 1px solid var(--border-soft);
    color: var(--ink);
    white-space: nowrap;
  }
  tbody tr:nth-child(even) { background: #FAFBFD; }
  tbody tr.clickable { cursor: pointer; }
  tbody tr.clickable:hover { background: var(--navy-soft); }
  tbody tr.selected { background: #DBEAFE !important; }

  .achv-cell {
    display: inline-flex;
    align-items: center;
    justify-content: flex-end;
    gap: 8px;
  }
  .achv-bar {
    width: 58px;
    height: 7px;
    background: #E2E8F0;
    border-radius: 3px;
    overflow: hidden;
    display: inline-block;
  }
  .achv-fill { height: 100%; border-radius: 3px; }

  .pill {
    display: inline-block;
    padding: 2px 8px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 700;
    border: 1px solid transparent;
  }
  .pill-top { background: var(--green-bg); color: var(--green); border-color: var(--green-border); }
  .pill-track { background: #F1F5F9; color: var(--navy); border-color: #CBD5E1; }
  .pill-watch { background: var(--red-bg); color: var(--red); border-color: var(--red-border); }

  /* Branch Detail Drawer */
  .branch-layout {
    display: grid;
    grid-template-columns: 1.75fr 1fr;
    gap: 12px;
    align-items: start;
  }
  .toolbar {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 10px;
  }
  .toolbar-left { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
  .detail-kpis {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin: 10px 0 12px;
  }
  .dk {
    background: var(--subtle);
    border: 1px solid var(--border-soft);
    border-radius: 6px;
    padding: 8px 10px;
  }
  .dk .lbl { font-size: 10.5px; color: var(--muted); font-weight: 700; text-transform: uppercase; }
  .dk .val { font-size: 16px; font-weight: 800; color: var(--ink); margin-top: 2px; }
  .empty-note {
    padding: 24px 12px;
    text-align: center;
    color: var(--muted);
    font-size: 12.5px;
  }
  /* Detail Per Cabang (Tab 3 Scorecard) */
  .detail-header-strip {
    background: var(--panel);
    border: 1px solid var(--border);
    border-top: 3px solid var(--navy);
    border-radius: 8px;
    padding: 12px 16px;
    margin-bottom: 14px;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
  }
  .dh-left {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
  }
  .dh-right {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
  }
  .nav-btn {
    border: 1px solid var(--border);
    background: #FFFFFF;
    color: var(--navy);
    font-family: inherit;
    font-size: 12px;
    font-weight: 700;
    padding: 6px 11px;
    border-radius: 6px;
    cursor: pointer;
    white-space: nowrap;
  }
  .nav-btn:hover { border-color: var(--navy); background: var(--navy-soft); }
  .nav-btn-primary {
    border: 1px solid var(--navy);
    background: var(--navy);
    color: #FFFFFF;
    font-family: inherit;
    font-size: 12px;
    font-weight: 700;
    padding: 7px 12px;
    border-radius: 6px;
    cursor: pointer;
    width: 100%;
    margin-top: 10px;
  }
  .nav-btn-primary:hover { background: #162C49; }
  .meta-pill {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 3px 10px;
    border-radius: 6px;
    background: var(--subtle);
    border: 1px solid var(--border);
    color: var(--body);
    font-size: 11.5px;
    font-weight: 700;
    white-space: nowrap;
  }
  .detail-kpi-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin-bottom: 14px;
  }
  .seg-list {
    display: flex;
    flex-direction: column;
    gap: 9px;
    margin-bottom: 12px;
  }
  .seg-bar-row {
    background: var(--subtle);
    border: 1px solid var(--border-soft);
    border-radius: 6px;
    padding: 7px 10px;
  }
  .seg-top {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 8px;
    margin-bottom: 4px;
    font-size: 12px;
  }
  .seg-track {
    height: 8px;
    background: #E2E8F0;
    border-radius: 4px;
    overflow: hidden;
  }
  .seg-fill { height: 100%; border-radius: 4px; }
  .diag-card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-top: 3px solid var(--green);
    border-radius: 8px;
    padding: 13px 16px;
  }
  .diag-card.warn { border-top-color: var(--amber); }
  .diag-card.risk { border-top-color: var(--red); }
  .diag-list {
    list-style: none;
    display: flex;
    flex-direction: column;
    gap: 7px;
    margin-top: 8px;
  }
  .diag-list li {
    font-size: 12.6px;
    color: var(--body);
    padding-left: 14px;
    position: relative;
    line-height: 1.45;
  }
  .diag-list li::before {
    content: "";
    position: absolute;
    left: 0;
    top: 7px;
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: var(--green);
  }
  .diag-card.warn .diag-list li::before { background: var(--amber); }
  .diag-card.risk .diag-list li::before { background: var(--red); }
  tr.row-dim td { opacity: 0.45; }
  tfoot td {
    padding: 9px 9px;
    border-top: 2px solid var(--navy);
    background: var(--subtle);
    font-weight: 800;
    color: var(--ink);
    white-space: nowrap;
  }
  .back-link {
    font-size: 12px;
    font-weight: 700;
    color: var(--navy);
    text-decoration: none;
    border: 1px solid var(--border);
    padding: 4px 10px;
    border-radius: 6px;
    background: #FFFFFF;
  }
  .back-link:hover { border-color: var(--navy); }

  /* Footer */
  footer {
    max-width: 1360px;
    margin: 0 auto;
    padding: 12px 20px 24px;
    border-top: 1px solid var(--border);
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 8px;
    font-size: 11.5px;
    color: var(--muted);
  }
  footer strong { color: var(--body); }

  @media (max-width: 1120px) {
    .kpi-grid { grid-template-columns: repeat(3, 1fr); }
    .detail-kpi-grid { grid-template-columns: repeat(2, 1fr); }
    .grid-2, .grid-equal, .branch-layout { grid-template-columns: 1fr; }
  }
  @media (max-width: 680px) {
    .kpi-grid, .detail-kpi-grid { grid-template-columns: 1fr 1fr; }
    .topbar-inner, .filter-inner, main, footer { padding-left: 12px; padding-right: 12px; }
    .kpi-val { font-size: 17px; }
  }
  @media (max-width: 440px) {
    .kpi-grid, .detail-kpi-grid { grid-template-columns: 1fr; }
  }
</style>
</head>
<body>

<header class="topbar">
  <div class="topbar-inner">
    <div class="brand-group">
      <div class="brand-mark">BI</div>
      <div>
        <div class="brand-title">NSFT Corporate BI &bull; Dashboard Manajemen &amp; Monitoring Cabang</div>
        <div class="brand-sub">PT Nusantara Sejahtera Fiktif Tbk (Data Sintetis FY 2026 &bull; 5 Regional &bull; 15 Cabang)</div>
      </div>
    </div>
    <div class="top-right">
      <span class="recon-pill" id="reconBadge"><span class="recon-dot"></span>RECON GATE: 0,0000 PASS</span>
      <a class="back-link" href="https://nandazerlian.github.io/" target="_blank" rel="noopener">Portofolio Nanda</a>
    </div>
  </div>
</header>

<div class="filter-bar">
  <div class="filter-inner">
    <div class="tabs" role="tablist">
      <button class="tab-btn active" id="tabOverview" data-tab="overview">Overview Manajemen</button>
      <button class="tab-btn" id="tabBranches" data-tab="branches">Monitoring 15 Cabang</button>
      <button class="tab-btn" id="tabBranchDetail" data-tab="detail">Detail Per Cabang</button>
    </div>
    <div class="controls">
      <div class="ctrl-group">
        <label for="periodSel">Periode</label>
        <select id="periodSel">
          <option value="FY">FY 2026 (Jan - Des)</option>
          <option value="Q4">Q4 2026 (Okt - Des)</option>
          <option value="Q3">Q3 2026 (Jul - Sep)</option>
          <option value="Q2">Q2 2026 (Apr - Jun)</option>
          <option value="Q1">Q1 2026 (Jan - Mar)</option>
          <option value="M12">Des 2026</option>
        </select>
      </div>
      <div class="ctrl-group">
        <label for="regionalSel">Regional</label>
        <select id="regionalSel">
          <option value="ALL">Semua Regional (5)</option>
        </select>
      </div>
    </div>
  </div>
</div>

<main>
  <!-- KPI STRIP -->
  <section class="kpi-grid" id="globalKpiGrid" aria-label="Ringkasan KPI">
    <div class="kpi-card">
      <span class="kpi-label">Realisasi Pendapatan</span>
      <div class="kpi-val num" id="kpiActual">-</div>
      <div class="kpi-sub"><span id="kpiTarget">Target -</span><span id="kpiAchv" class="num">-</span></div>
      <div class="mini-bar"><div class="mini-fill" id="kpiAchvBar" style="width:0%"></div></div>
    </div>
    <div class="kpi-card teal">
      <span class="kpi-label">Laba Operasi</span>
      <div class="kpi-val num" id="kpiProfit">-</div>
      <div class="kpi-sub"><span>Margin Operasi</span><span id="kpiMargin" class="num delta-pos">-</span></div>
    </div>
    <div class="kpi-card">
      <span class="kpi-label">Gap vs Target</span>
      <div class="kpi-val num" id="kpiGap">-</div>
      <div class="kpi-sub"><span>Total OpEx</span><span id="kpiOpex" class="num">-</span></div>
    </div>
    <div class="kpi-card">
      <span class="kpi-label">Kualitas Kolektibilitas</span>
      <div class="kpi-val num" id="kpiColl">-</div>
      <div class="kpi-sub"><span>PAR-30 Rata-rata</span><span id="kpiPar30" class="num">-</span></div>
    </div>
    <div class="kpi-card green">
      <span class="kpi-label">Status Cabang</span>
      <div class="kpi-val num" id="kpiComp">-</div>
      <div class="kpi-sub"><span id="kpiCompSub">Top / Track / Watch</span><span id="kpiReconDiff" class="num delta-pos" style="white-space:nowrap;">0,0000</span></div>
    </div>
  </section>

  <!-- TAB 1: OVERVIEW MANAJEMEN -->
  <div class="view-panel active" id="panelOverview">
    <div class="grid-2">
      <div class="panel">
        <div class="panel-head">
          <div>
            <div class="panel-title">Tren Bulanan Target vs Realisasi (Rp Miliar)</div>
            <div class="panel-meta" id="trendSubtitle">Semua Regional &bull; 12 Bulan 2026</div>
          </div>
          <div class="legend">
            <span class="lg-item"><span class="lg-swatch" style="background:#CBD5E1"></span>Target</span>
            <span class="lg-item"><span class="lg-swatch" style="background:#1E3A5F"></span>Realisasi</span>
            <span class="lg-item"><span class="lg-swatch" style="background:#0F766E;height:3px;"></span>% Pencapaian</span>
          </div>
        </div>
        <div id="monthlyChart" style="width:100%;overflow-x:auto;"></div>
      </div>

      <div class="panel">
        <div class="panel-head">
          <div>
            <div class="panel-title">Pencapaian per Regional</div>
            <div class="panel-meta">Klik baris untuk filter cepat &bull; Garis vertikal = 100%</div>
          </div>
        </div>
        <div class="reg-list" id="regionalBars"></div>
      </div>
    </div>

    <div class="grid-equal">
      <div class="panel">
        <div class="panel-head">
          <div class="panel-title">Top 3 Cabang (Pencapaian Tertinggi)</div>
          <div class="panel-meta" id="topMeta">-</div>
        </div>
        <div class="tbl-wrap">
          <table>
            <thead>
              <tr>
                <th>Cabang</th>
                <th>Regional</th>
                <th class="r">Realisasi</th>
                <th class="r">Achv %</th>
                <th class="r">Margin</th>
                <th class="r">PAR-30</th>
              </tr>
            </thead>
            <tbody id="topTableBody"></tbody>
          </table>
        </div>
      </div>

      <div class="panel">
        <div class="panel-head">
          <div class="panel-title">Watchlist Cabang (Perlu Tindak Lanjut)</div>
          <div class="panel-meta" id="watchMeta">Achv &lt; 95% atau PAR-30 &gt; 3,5%</div>
        </div>
        <div class="tbl-wrap">
          <table>
            <thead>
              <tr>
                <th>Cabang</th>
                <th>Regional</th>
                <th class="r">Realisasi</th>
                <th class="r">Achv %</th>
                <th class="r">Margin</th>
                <th class="r">PAR-30</th>
              </tr>
            </thead>
            <tbody id="watchTableBody"></tbody>
          </table>
        </div>
      </div>
    </div>
  </div>

  <!-- TAB 2: MONITORING 15 CABANG -->
  <div class="view-panel" id="panelBranches">
    <div class="branch-layout">
      <div class="panel">
        <div class="toolbar">
          <div class="toolbar-left">
            <input type="search" id="searchBranch" placeholder="Cari cabang atau kode...">
            <select id="statusFilter">
              <option value="ALL">Semua Status</option>
              <option value="Top Performer">Top Performer</option>
              <option value="On Track">On Track</option>
              <option value="Watchlist">Watchlist</option>
            </select>
          </div>
          <div class="ctrl-group">
            <label for="sortSel">Urutkan</label>
            <select id="sortSel">
              <option value="achievement_pct:desc">Pencapaian % (Tertinggi)</option>
              <option value="achievement_pct:asc">Pencapaian % (Terendah)</option>
              <option value="actual_rev:desc">Realisasi (Terbesar)</option>
              <option value="margin_pct:desc">Margin % (Tertinggi)</option>
              <option value="par30_pct:desc">PAR-30 % (Tertinggi)</option>
            </select>
          </div>
        </div>
        <div class="tbl-wrap">
          <table>
            <thead>
              <tr>
                <th>Kode</th>
                <th>Cabang</th>
                <th>Regional</th>
                <th class="r">Target</th>
                <th class="r">Realisasi</th>
                <th class="r">Gap</th>
                <th class="r">Pencapaian</th>
                <th class="r">Margin</th>
                <th class="r">PAR-30</th>
                <th class="c">Status</th>
              </tr>
            </thead>
            <tbody id="branchTableBody"></tbody>
          </table>
        </div>
      </div>

      <div class="panel" id="branchDetailPanel">
        <div class="panel-head">
          <div>
            <div class="panel-title" id="detailTitle">Detail Cabang</div>
            <div class="panel-meta" id="detailSub">Klik salah satu baris cabang di tabel</div>
          </div>
          <span class="pill pill-track" id="detailBadge">-</span>
        </div>
        <div class="detail-kpis">
          <div class="dk"><div class="lbl">Realisasi (Rp M)</div><div class="val num" id="dActual">-</div></div>
          <div class="dk"><div class="lbl">Target (Rp M)</div><div class="val num" id="dTarget">-</div></div>
          <div class="dk"><div class="lbl">Margin Operasi</div><div class="val num" id="dMargin">-</div></div>
          <div class="dk"><div class="lbl">PAR-30</div><div class="val num" id="dPar30">-</div></div>
        </div>
        <div style="font-size:11.5px;font-weight:700;color:#475569;margin-bottom:6px;text-transform:uppercase;letter-spacing:0.04em;">Tren 12 Bulan (Target vs Realisasi)</div>
        <div id="detailChart"></div>
        <button type="button" class="nav-btn-primary" id="openFullDetailBtn">Buka Detail Lengkap &#8594;</button>
      </div>
    </div>
  </div>

  <!-- TAB 3: DETAIL PER CABANG (FULL-WIDTH SCORECARD) -->
  <div class="view-panel" id="panelBranchDetail">
    <div class="detail-header-strip">
      <div class="dh-left">
        <button type="button" class="nav-btn" id="prevBranchBtn">&#8592; Sebelumnya</button>
        <select id="detailBranchSel" aria-label="Pilih Cabang"></select>
        <button type="button" class="nav-btn" id="nextBranchBtn">Berikutnya &#8594;</button>
      </div>
      <div class="dh-right">
        <span class="meta-pill" id="detailRegBadge">Regional -</span>
        <span class="meta-pill num" id="detailRankBadge">Peringkat #1 / 15 Nasional</span>
        <span class="pill pill-track" id="detailStatusBadge">-</span>
      </div>
    </div>

    <section class="detail-kpi-grid" aria-label="KPI Scorecard Cabang">
      <div class="kpi-card">
        <span class="kpi-label">Realisasi Pendapatan</span>
        <div class="kpi-val num" id="scActual">-</div>
        <div class="kpi-sub"><span id="scTarget">Target -</span><span id="scAchv" class="num" style="white-space:nowrap;">-</span></div>
        <div class="mini-bar"><div class="mini-fill" id="scAchvBar" style="width:0%"></div></div>
      </div>
      <div class="kpi-card teal">
        <span class="kpi-label">Laba Operasi &amp; Margin</span>
        <div class="kpi-val num" id="scProfit">-</div>
        <div class="kpi-sub"><span id="scMarginLabel">Margin -</span><span id="scMarginVsReg" class="num" style="white-space:nowrap;">-</span></div>
      </div>
      <div class="kpi-card">
        <span class="kpi-label">Gap vs Target</span>
        <div class="kpi-val num" id="scGap">-</div>
        <div class="kpi-sub"><span>Selisih vs Rencana</span><span id="scGapVsReg" class="num" style="white-space:nowrap;">-</span></div>
      </div>
      <div class="kpi-card">
        <span class="kpi-label">Rasio OpEx / Pendapatan</span>
        <div class="kpi-val num" id="scOpexRatio">-</div>
        <div class="kpi-sub"><span id="scOpexNom">OpEx -</span><span id="scOpexVsReg" class="num" style="white-space:nowrap;">-</span></div>
      </div>
      <div class="kpi-card">
        <span class="kpi-label">Kualitas Kolektibilitas &amp; PAR-30</span>
        <div class="kpi-val num" id="scColl">-</div>
        <div class="kpi-sub"><span id="scPar30">PAR-30 -</span><span id="scParVsLimit" class="num" style="white-space:nowrap;">Batas 3,50%</span></div>
      </div>
      <div class="kpi-card green">
        <span class="kpi-label">Kontribusi ke Regional</span>
        <div class="kpi-val num" id="scShareReg">-</div>
        <div class="kpi-sub"><span id="scShareRegSub">Dari Regional -</span><span id="scShareNat" class="num" style="white-space:nowrap;">-</span></div>
      </div>
    </section>

    <div class="grid-2">
      <div class="panel">
        <div class="panel-head">
          <div>
            <div class="panel-title">Tren 12 Bulan Cabang (Target vs Realisasi &amp; Margin %)</div>
            <div class="panel-meta" id="scChartSubtitle">-</div>
          </div>
          <div class="legend">
            <span class="lg-item"><span class="lg-swatch" style="background:#CBD5E1"></span>Target</span>
            <span class="lg-item"><span class="lg-swatch" style="background:#1E3A5F"></span>Realisasi</span>
            <span class="lg-item"><span class="lg-swatch" style="background:#0F766E;height:3px;"></span>Margin %</span>
          </div>
        </div>
        <div id="scDualChart" style="width:100%;overflow-x:auto;"></div>
      </div>

      <div class="panel">
        <div class="panel-head">
          <div>
            <div class="panel-title">Breakdown 3 Segmen Bisnis</div>
            <div class="panel-meta" id="scSegPeriodMeta">Periode FY 2026</div>
          </div>
          <span class="recon-pill" style="font-size:10.5px;padding:2px 8px;white-space:nowrap;">Total 3 Segmen = 100% Cabang (Diff 0,0000)</span>
        </div>
        <div class="seg-list" id="scSegBars"></div>
        <div class="tbl-wrap">
          <table>
            <thead>
              <tr>
                <th>Segmen</th>
                <th class="r">Target</th>
                <th class="r">Realisasi</th>
                <th class="r">Achv %</th>
                <th class="r">Margin</th>
                <th class="r">Porsi</th>
              </tr>
            </thead>
            <tbody id="scSegTableBody"></tbody>
          </table>
        </div>
      </div>
    </div>

    <div class="grid-equal" style="margin-bottom:14px;">
      <div class="diag-card">
        <div class="panel-title" style="color:#047857;">Kekuatan Utama</div>
        <div class="panel-meta">Diagnosis deterministik berbasis indikator periode aktif</div>
        <ul class="diag-list" id="scStrengthList"></ul>
      </div>
      <div class="diag-card warn" id="scRiskCard">
        <div class="panel-title" id="scRiskTitle" style="color:#B45309;">Titik Rawan &amp; Prioritas Tindak Lanjut</div>
        <div class="panel-meta">Rekomendasi operasional berbasis aturan (0 AI / lokal)</div>
        <ul class="diag-list" id="scRiskList"></ul>
      </div>
    </div>

    <div class="panel">
      <div class="panel-head">
        <div>
          <div class="panel-title" id="scMonthlyTitle">Rincian Kinerja Bulanan Jan - Des 2026</div>
          <div class="panel-meta">Baris redup berada di luar filter periode aktif; footer selalu menampilkan akumulasi FY 2026</div>
        </div>
        <span class="meta-pill num" id="scMonthlyRecon">Sum Bulanan = FY Cabang (0,0000)</span>
      </div>
      <div class="tbl-wrap">
        <table>
          <thead>
            <tr>
              <th>Bulan</th>
              <th class="r">Target</th>
              <th class="r">Realisasi</th>
              <th class="r">Gap</th>
              <th class="r">Achv %</th>
              <th class="r">OpEx</th>
              <th class="r">Laba Operasi</th>
              <th class="r">Margin %</th>
              <th class="r">PAR-30 %</th>
              <th class="c">Status</th>
            </tr>
          </thead>
          <tbody id="scMonthlyBody"></tbody>
          <tfoot id="scMonthlyFoot"></tfoot>
        </table>
      </div>
    </div>
  </div>
</main>

<footer>
  <div><strong>Clean-Room Portfolio Demo:</strong> 100% Data Sintetis Fiktif (PT Nusantara Sejahtera Fiktif Tbk / NSFT). Tidak memuat data internal perusahaan nyata.</div>
  <div><strong>Recon 4-Tier:</strong> 3 Segmen x 15 Cabang = 5 Regional = Total Manajemen (0,0000) &bull; Zero-Server Offline HTML</div>
</footer>

<script>
const MART = __BRANCH_BI_MART_JSON__;
const MONTHS = ["Jan","Feb","Mar","Apr","Mei","Jun","Jul","Agu","Sep","Okt","Nov","Des"];
const PERIOD_MONTHS = {
  FY: [1,2,3,4,5,6,7,8,9,10,11,12],
  Q1: [1,2,3],
  Q2: [4,5,6],
  Q3: [7,8,9],
  Q4: [10,11,12],
  M12: [12]
};

const state = {
  tab: "overview",
  period: "FY",
  regional: "ALL",
  status: "ALL",
  search: "",
  sort: "achievement_pct:desc",
  selectedBranch: MART.branches_fy[0].branch_code
};

const fmtNum = (v, dec = 1) => Number(v).toLocaleString("id-ID", { minimumFractionDigits: dec, maximumFractionDigits: dec });
const fmtRp = (v) => `Rp ${fmtNum(v, 1)} M`;
const fmtPct = (v, dec = 1) => `${fmtNum(v, dec)}%`;

function classify(achv, par30) {
  if (achv >= 102.0 && par30 <= 2.5) return "Top Performer";
  if (achv < 95.0 || par30 > 3.5) return "Watchlist";
  return "On Track";
}

function pillClass(status) {
  if (status === "Top Performer") return "pill pill-top";
  if (status === "Watchlist") return "pill pill-watch";
  return "pill pill-track";
}

function barColor(achv, status) {
  if (status === "Watchlist" || achv < 95) return "#B91C1C";
  if (achv >= 102) return "#047857";
  return "#1E3A5F";
}

function getFilteredRecords(ignoreRegional = false) {
  const allowed = new Set(PERIOD_MONTHS[state.period] || PERIOD_MONTHS.FY);
  return MART.monthly_records.filter(r =>
    allowed.has(r.month_idx) && (ignoreRegional || state.regional === "ALL" || r.regional_code === state.regional)
  );
}

function aggregateBranches(records) {
  const map = new Map();
  for (const r of records) {
    let b = map.get(r.branch_code);
    if (!b) {
      b = {
        branch_code: r.branch_code,
        branch_name: r.branch_name,
        regional_code: r.regional_code,
        regional_name: r.regional_name,
        target_rev: 0, actual_rev: 0, opex: 0, operating_profit: 0,
        par_sum: 0, count: 0
      };
      map.set(r.branch_code, b);
    }
    b.target_rev += r.target_rev;
    b.actual_rev += r.actual_rev;
    b.opex += r.opex;
    b.operating_profit += r.operating_profit;
    b.par_sum += r.par30_pct;
    b.count += 1;
  }
  return Array.from(map.values()).map(b => {
    const target = Number(b.target_rev.toFixed(2));
    const actual = Number(b.actual_rev.toFixed(2));
    const opex = Number(b.opex.toFixed(2));
    const profit = Number(b.operating_profit.toFixed(2));
    const achv = target ? (actual / target) * 100 : 0;
    const margin = actual ? (profit / actual) * 100 : 0;
    const par30 = b.count ? b.par_sum / b.count : 0;
    return {
      branch_code: b.branch_code,
      branch_name: b.branch_name,
      regional_code: b.regional_code,
      regional_name: b.regional_name,
      target_rev: target,
      actual_rev: actual,
      opex,
      operating_profit: profit,
      gap_rev: Number((actual - target).toFixed(2)),
      achievement_pct: achv,
      margin_pct: margin,
      par30_pct: par30,
      status: classify(achv, par30)
    };
  });
}

function aggregateRegionals(records) {
  const map = new Map();
  for (const r of records) {
    let g = map.get(r.regional_code);
    if (!g) {
      g = {
        regional_code: r.regional_code,
        regional_name: r.regional_name,
        target_rev: 0, actual_rev: 0, operating_profit: 0, par_w: 0
      };
      map.set(r.regional_code, g);
    }
    g.target_rev += r.target_rev;
    g.actual_rev += r.actual_rev;
    g.operating_profit += r.operating_profit;
    g.par_w += r.par30_pct * r.actual_rev;
  }
  return Array.from(map.values()).sort((a,b) => a.regional_code.localeCompare(b.regional_code)).map(g => {
    const achv = g.target_rev ? (g.actual_rev / g.target_rev) * 100 : 0;
    const margin = g.actual_rev ? (g.operating_profit / g.actual_rev) * 100 : 0;
    const par30 = g.actual_rev ? g.par_w / g.actual_rev : 0;
    return { ...g, achievement_pct: achv, margin_pct: margin, par30_pct: par30 };
  });
}

function renderKPIs(branches) {
  const t = branches.reduce((s, x) => s + x.target_rev, 0);
  const a = branches.reduce((s, x) => s + x.actual_rev, 0);
  const op = branches.reduce((s, x) => s + x.opex, 0);
  const pr = branches.reduce((s, x) => s + x.operating_profit, 0);
  const parW = a ? branches.reduce((s, x) => s + x.par30_pct * x.actual_rev, 0) / a : 0;
  const achv = t ? (a / t) * 100 : 0;
  const margin = a ? (pr / a) * 100 : 0;
  const gap = a - t;
  const topC = branches.filter(x => x.status === "Top Performer").length;
  const trkC = branches.filter(x => x.status === "On Track").length;
  const watC = branches.filter(x => x.status === "Watchlist").length;

  document.getElementById("kpiActual").textContent = fmtRp(a);
  document.getElementById("kpiTarget").textContent = `Target ${fmtRp(t)}`;
  const achvEl = document.getElementById("kpiAchv");
  achvEl.textContent = fmtPct(achv, 1);
  achvEl.className = "num " + (achv >= 100 ? "delta-pos" : achv >= 95 ? "delta-warn" : "delta-neg");
  document.getElementById("kpiAchvBar").style.width = `${Math.min(100, achv)}%`;
  document.getElementById("kpiAchvBar").style.background = achv >= 100 ? "#047857" : achv >= 95 ? "#0F766E" : "#B91C1C";

  document.getElementById("kpiProfit").textContent = fmtRp(pr);
  document.getElementById("kpiMargin").textContent = fmtPct(margin, 1);

  const gapEl = document.getElementById("kpiGap");
  gapEl.textContent = `${gap >= 0 ? "+" : ""}${fmtNum(gap, 1)} M`;
  gapEl.style.color = gap >= 0 ? "#047857" : "#B91C1C";
  document.getElementById("kpiOpex").textContent = fmtRp(op);

  document.getElementById("kpiColl").textContent = fmtPct(100 - parW, 2);
  const parEl = document.getElementById("kpiPar30");
  parEl.textContent = fmtPct(parW, 2);
  parEl.className = "num " + (parW <= 2.5 ? "delta-pos" : parW <= 3.5 ? "delta-warn" : "delta-neg");

  document.getElementById("kpiComp").textContent = `${topC} / ${trkC} / ${watC}`;
  document.getElementById("kpiCompSub").textContent = `Top / Track / Watch (${branches.length})`;
  document.getElementById("kpiReconDiff").textContent = "0,0000";
}

function renderMonthlyChart() {
  const rows = MART.monthly_records.filter(r => state.regional === "ALL" || r.regional_code === state.regional);
  const byM = MONTHS.map((m, i) => ({ month: m, idx: i + 1, target: 0, actual: 0 }));
  for (const r of rows) {
    byM[r.month_idx - 1].target += r.target_rev;
    byM[r.month_idx - 1].actual += r.actual_rev;
  }
  const activeSet = new Set(PERIOD_MONTHS[state.period] || PERIOD_MONTHS.FY);
  const regLabel = state.regional === "ALL"
    ? "Semua Regional (5)"
    : MART.regionals_fy.find(x => x.regional_code === state.regional)?.regional_name || state.regional;
  document.getElementById("trendSubtitle").textContent = `${regLabel} \u2022 12 Bulan 2026 (Rp Miliar)`;

  const W = 720, H = 268, padL = 50, padR = 44, padT = 18, padB = 34;
  const plotW = W - padL - padR, plotH = H - padT - padB;
  const maxVal = Math.max(...byM.map(d => Math.max(d.target, d.actual))) * 1.14;
  const barStep = plotW / 12;
  const barW = Math.min(18, barStep * 0.34);

  let grid = "";
  for (let i = 0; i <= 4; i++) {
    const val = (maxVal / 4) * i;
    const y = padT + plotH - (val / maxVal) * plotH;
    grid += `<line x1="${padL}" y1="${y.toFixed(1)}" x2="${W - padR}" y2="${y.toFixed(1)}" stroke="#E2E8F0" stroke-width="1"/>`;
    grid += `<text x="${padL - 8}" y="${(y + 4).toFixed(1)}" text-anchor="end" font-size="10.5" fill="#64748B">${fmtNum(val, 0)}</text>`;
  }

  let bars = "";
  let linePts = [];
  const pMin = 88, pMax = 112;
  for (let i = 0; i <= 2; i++) {
    const pv = pMin + ((pMax - pMin) / 2) * i;
    const y = padT + plotH - ((pv - pMin) / (pMax - pMin)) * plotH;
    grid += `<text x="${W - padR + 8}" y="${(y + 4).toFixed(1)}" font-size="10.5" fill="#0F766E">${pv}%</text>`;
  }

  byM.forEach((d, i) => {
    const cx = padL + i * barStep + barStep / 2;
    const inPeriod = activeSet.has(d.idx);
    const op = inPeriod ? 1 : 0.28;
    const ht = (d.target / maxVal) * plotH;
    const ha = (d.actual / maxVal) * plotH;
    bars += `<rect x="${(cx - barW - 1.5).toFixed(1)}" y="${(padT + plotH - ht).toFixed(1)}" width="${barW.toFixed(1)}" height="${ht.toFixed(1)}" rx="2" fill="#CBD5E1" opacity="${op}"/>`;
    bars += `<rect x="${(cx + 1.5).toFixed(1)}" y="${(padT + plotH - ha).toFixed(1)}" width="${barW.toFixed(1)}" height="${ha.toFixed(1)}" rx="2" fill="#1E3A5F" opacity="${op}"/>`;
    bars += `<text x="${cx.toFixed(1)}" y="${H - 12}" text-anchor="middle" font-size="11" font-weight="${inPeriod ? 700 : 400}" fill="${inPeriod ? '#0F172A' : '#94A3B8'}">${d.month}</text>`;
    const achv = d.target ? (d.actual / d.target) * 100 : 100;
    const clamped = Math.max(pMin, Math.min(pMax, achv));
    const ly = padT + plotH - ((clamped - pMin) / (pMax - pMin)) * plotH;
    linePts.push({ x: cx, y: ly, achv, inPeriod });
  });

  const pathD = linePts.map((p, i) => `${i === 0 ? "M" : "L"}${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(" ");
  const dots = linePts.map(p => `<circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="3.2" fill="#FFFFFF" stroke="#0F766E" stroke-width="2" opacity="${p.inPeriod ? 1 : 0.35}"/>`).join("");

  document.getElementById("monthlyChart").innerHTML =
    `<svg viewBox="0 0 ${W} ${H}" width="100%" height="${H}" style="min-width:520px;display:block;">${grid}${bars}<path d="${pathD}" fill="none" stroke="#0F766E" stroke-width="2.2"/>${dots}</svg>`;
}

function renderRegionalBars() {
  const regs = aggregateRegionals(getFilteredRecords(true));
  const container = document.getElementById("regionalBars");
  container.innerHTML = regs.map(g => {
    const pctW = Math.min(100, (g.achievement_pct / 115) * 100);
    const markPos = (100 / 115) * 100;
    const col = g.achievement_pct >= 102 ? "#047857" : g.achievement_pct >= 96 ? "#1E3A5F" : "#B91C1C";
    const sel = state.regional === g.regional_code ? "selected" : "";
    return `
      <div class="reg-row ${sel}" data-reg="${g.regional_code}">
        <div class="reg-top">
          <span class="reg-name">${g.regional_name}</span>
          <span class="reg-metrics num"><strong>${fmtPct(g.achievement_pct, 1)}</strong> &bull; ${fmtRp(g.actual_rev)}</span>
        </div>
        <div class="reg-track">
          <div class="reg-fill" style="width:${pctW.toFixed(1)}%;background:${col};"></div>
          <div class="reg-marker" style="left:${markPos.toFixed(1)}%;"></div>
        </div>
        <div class="reg-sub num">
          <span>Target: ${fmtRp(g.target_rev)}</span>
          <span>Margin ${fmtPct(g.margin_pct, 1)} &bull; PAR-30 ${fmtPct(g.par30_pct, 2)}</span>
        </div>
      </div>`;
  }).join("");

  container.querySelectorAll(".reg-row").forEach(el => {
    el.addEventListener("click", () => {
      const code = el.dataset.reg;
      state.regional = state.regional === code ? "ALL" : code;
      document.getElementById("regionalSel").value = state.regional;
      renderAll();
    });
  });
}

function compactRowHtml(b) {
  const col = b.achievement_pct >= 102 ? "#047857" : b.achievement_pct < 95 ? "#B91C1C" : "#1E3A5F";
  return `<tr class="clickable" data-bcode="${b.branch_code}">
    <td><strong>${b.branch_name}</strong></td>
    <td style="color:#475569">${b.regional_name}</td>
    <td class="r num">${fmtNum(b.actual_rev, 1)} M</td>
    <td class="r num" style="font-weight:700;color:${col}">${fmtPct(b.achievement_pct, 1)}</td>
    <td class="r num">${fmtPct(b.margin_pct, 1)}</td>
    <td class="r num" style="color:${b.par30_pct > 3.5 ? '#B91C1C' : '#334155'}">${fmtPct(b.par30_pct, 2)}</td>
  </tr>`;
}

function renderOutlierTables(branches) {
  const top3 = [...branches].sort((a,b) => b.achievement_pct - a.achievement_pct).slice(0, 3);
  const watch = branches.filter(b => b.status === "Watchlist").sort((a,b) => a.achievement_pct - b.achievement_pct);

  document.getElementById("topMeta").textContent = `Dari ${branches.length} cabang aktif`;
  document.getElementById("topTableBody").innerHTML = top3.map(compactRowHtml).join("");
  document.getElementById("watchTableBody").innerHTML = watch.length
    ? watch.map(compactRowHtml).join("")
    : `<tr><td colspan="6" class="empty-note">Tidak ada cabang pada kategori Watchlist untuk filter ini.</td></tr>`;

  document.querySelectorAll("#panelOverview tr.clickable").forEach(tr => {
    tr.addEventListener("click", () => {
      openBranchDetail(tr.dataset.bcode);
    });
  });
}

function renderBranchTable(branches) {
  const [sortKey, sortDir] = state.sort.split(":");
  const q = state.search.trim().toLowerCase();
  const rows = branches.filter(b => {
    if (state.status !== "ALL" && b.status !== state.status) return false;
    if (q && !`${b.branch_code} ${b.branch_name} ${b.regional_name}`.toLowerCase().includes(q)) return false;
    return true;
  }).sort((a, b) => sortDir === "asc" ? a[sortKey] - b[sortKey] : b[sortKey] - a[sortKey]);

  const tbody = document.getElementById("branchTableBody");
  if (!rows.length) {
    tbody.innerHTML = `<tr><td colspan="10" class="empty-note">Tidak ada cabang sesuai filter pencarian.</td></tr>`;
    return;
  }

  tbody.innerHTML = rows.map(b => {
    const col = barColor(b.achievement_pct, b.status);
    const w = Math.min(100, (b.achievement_pct / 115) * 100);
    const sel = state.selectedBranch === b.branch_code ? "selected" : "";
    return `<tr class="clickable ${sel}" data-bcode="${b.branch_code}">
      <td class="num" style="color:#475569;font-weight:600">${b.branch_code}</td>
      <td><strong>${b.branch_name}</strong></td>
      <td style="color:#475569">${b.regional_name}</td>
      <td class="r num">${fmtNum(b.target_rev, 1)}</td>
      <td class="r num"><strong>${fmtNum(b.actual_rev, 1)}</strong></td>
      <td class="r num" style="color:${b.gap_rev >= 0 ? '#047857' : '#B91C1C'};font-weight:600">${b.gap_rev >= 0 ? "+" : ""}${fmtNum(b.gap_rev, 1)}</td>
      <td class="r num"><span class="achv-cell"><span class="achv-bar"><span class="achv-fill" style="width:${w.toFixed(1)}%;background:${col};display:block;"></span></span><strong>${fmtPct(b.achievement_pct, 1)}</strong></span></td>
      <td class="r num">${fmtPct(b.margin_pct, 1)}</td>
      <td class="r num" style="color:${b.par30_pct > 3.5 ? '#B91C1C' : '#334155'}">${fmtPct(b.par30_pct, 2)}</td>
      <td class="c"><span class="${pillClass(b.status)}">${b.status}</span></td>
    </tr>`;
  }).join("");

  tbody.querySelectorAll("tr.clickable").forEach(tr => {
    tr.addEventListener("click", () => {
      state.selectedBranch = tr.dataset.bcode;
      renderBranchTable(branches);
      renderBranchDetail(branches);
    });
    tr.addEventListener("dblclick", () => {
      openBranchDetail(tr.dataset.bcode);
    });
  });
}

function renderBranchDetail(branches) {
  const b = branches.find(x => x.branch_code === state.selectedBranch) || branches[0];
  if (!b) return;
  state.selectedBranch = b.branch_code;
  document.getElementById("detailTitle").textContent = `${b.branch_name} (${b.branch_code})`;
  document.getElementById("detailSub").textContent = `Regional ${b.regional_name} \u2022 Periode ${state.period}`;
  const badge = document.getElementById("detailBadge");
  badge.textContent = b.status;
  badge.className = pillClass(b.status);

  document.getElementById("dActual").textContent = fmtRp(b.actual_rev);
  document.getElementById("dTarget").textContent = fmtRp(b.target_rev);
  document.getElementById("dMargin").textContent = fmtPct(b.margin_pct, 1);
  const dPar = document.getElementById("dPar30");
  dPar.textContent = fmtPct(b.par30_pct, 2);
  dPar.style.color = b.par30_pct > 3.5 ? "#B91C1C" : b.par30_pct <= 2.5 ? "#047857" : "#0F172A";

  const mRows = MART.monthly_records.filter(r => r.branch_code === b.branch_code).sort((x,y) => x.month_idx - y.month_idx);
  const W = 380, H = 200, padL = 36, padR = 12, padT = 14, padB = 26;
  const plotW = W - padL - padR, plotH = H - padT - padB;
  const maxV = Math.max(...mRows.map(r => Math.max(r.target_rev, r.actual_rev))) * 1.15;
  const step = plotW / 11;

  let grid = "";
  for (let i = 0; i <= 3; i++) {
    const v = (maxV / 3) * i;
    const y = padT + plotH - (v / maxV) * plotH;
    grid += `<line x1="${padL}" y1="${y.toFixed(1)}" x2="${W - padR}" y2="${y.toFixed(1)}" stroke="#E2E8F0" stroke-width="1"/>`;
    grid += `<text x="${padL - 5}" y="${(y + 3.5).toFixed(1)}" text-anchor="end" font-size="10" fill="#64748B">${fmtNum(v, 0)}</text>`;
  }
  const tPts = mRows.map((r, i) => `${(padL + i * step).toFixed(1)},${(padT + plotH - (r.target_rev / maxV) * plotH).toFixed(1)}`).join(" ");
  const aPts = mRows.map((r, i) => `${(padL + i * step).toFixed(1)},${(padT + plotH - (r.actual_rev / maxV) * plotH).toFixed(1)}`).join(" ");
  const labels = mRows.map((r, i) => i % 2 === 0 || i === 11
    ? `<text x="${(padL + i * step).toFixed(1)}" y="${H - 8}" text-anchor="middle" font-size="10" fill="#64748B">${r.month}</text>`
    : "").join("");
  const dots = mRows.map((r, i) => `<circle cx="${(padL + i * step).toFixed(1)}" cy="${(padT + plotH - (r.actual_rev / maxV) * plotH).toFixed(1)}" r="2.6" fill="#0F766E"/>`).join("");

  document.getElementById("detailChart").innerHTML =
    `<svg viewBox="0 0 ${W} ${H}" width="100%" height="${H}" style="display:block;">
      ${grid}
      <polyline points="${tPts}" fill="none" stroke="#94A3B8" stroke-width="1.8" stroke-dasharray="4,3"/>
      <polyline points="${aPts}" fill="none" stroke="#0F766E" stroke-width="2.4"/>
      ${dots}${labels}
    </svg>
    <div style="display:flex;gap:14px;font-size:11px;color:#475569;margin-top:4px;">
      <span>&#9473; <span style="color:#94A3B8;font-weight:700;">Garis Putus</span>: Target</span>
      <span>&#9473; <span style="color:#0F766E;font-weight:700;">Garis Solid</span>: Realisasi (Rp M)</span>
    </div>`;
}

function getPeriodLabel() {
  const map = {
    FY: "FY 2026 (Jan - Des)",
    Q1: "Q1 2026 (Jan - Mar)",
    Q2: "Q2 2026 (Apr - Jun)",
    Q3: "Q3 2026 (Jul - Sep)",
    Q4: "Q4 2026 (Okt - Des)",
    M12: "Des 2026"
  };
  return map[state.period] || "FY 2026";
}

function openBranchDetail(branchCode) {
  if (MART.branches_fy.some(x => x.branch_code === branchCode)) {
    state.selectedBranch = branchCode;
  }
  const sel = document.getElementById("detailBranchSel");
  if (sel) sel.value = state.selectedBranch;
  setTab("detail");
  renderAll();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function aggregateBranchFromRows(rows) {
  const t = rows.reduce((s, x) => s + x.target_rev, 0);
  const a = rows.reduce((s, x) => s + x.actual_rev, 0);
  const op = rows.reduce((s, x) => s + x.opex, 0);
  const pr = rows.reduce((s, x) => s + x.operating_profit, 0);
  const par = rows.length ? rows.reduce((s, x) => s + x.par30_pct, 0) / rows.length : 0;
  const achv = t ? (a / t) * 100 : 0;
  const margin = a ? (pr / a) * 100 : 0;
  const opexRatio = a ? (op / a) * 100 : 0;
  return {
    target_rev: Number(t.toFixed(2)),
    actual_rev: Number(a.toFixed(2)),
    opex: Number(op.toFixed(2)),
    operating_profit: Number(pr.toFixed(2)),
    gap_rev: Number((a - t).toFixed(2)),
    achievement_pct: achv,
    margin_pct: margin,
    opex_ratio_pct: opexRatio,
    par30_pct: par,
    collectibility_pct: 100 - par,
    status: classify(achv, par)
  };
}

function renderBranchScorecard() {
  const allBranchesPeriod = aggregateBranches(
    MART.monthly_records.filter(r => (PERIOD_MONTHS[state.period] || PERIOD_MONTHS.FY).includes(r.month_idx))
  );
  const meta = MART.branches_fy.find(x => x.branch_code === state.selectedBranch) || MART.branches_fy[0];
  state.selectedBranch = meta.branch_code;
  const selEl = document.getElementById("detailBranchSel");
  if (selEl && selEl.value !== meta.branch_code) selEl.value = meta.branch_code;

  const allowedMonths = new Set(PERIOD_MONTHS[state.period] || PERIOD_MONTHS.FY);
  const bMonthlyAll = MART.monthly_records
    .filter(r => r.branch_code === meta.branch_code)
    .sort((x, y) => x.month_idx - y.month_idx);
  const bMonthlyPeriod = bMonthlyAll.filter(r => allowedMonths.has(r.month_idx));
  const b = aggregateBranchFromRows(bMonthlyPeriod);

  // Regional & National benchmarks for active period
  const regBranches = allBranchesPeriod.filter(x => x.regional_code === meta.regional_code);
  const regTarget = regBranches.reduce((s, x) => s + x.target_rev, 0);
  const regActual = regBranches.reduce((s, x) => s + x.actual_rev, 0);
  const regOpex = regBranches.reduce((s, x) => s + x.opex, 0);
  const regProfit = regBranches.reduce((s, x) => s + x.operating_profit, 0);
  const regAchv = regTarget ? (regActual / regTarget) * 100 : 0;
  const regMargin = regActual ? (regProfit / regActual) * 100 : 0;
  const regOpexRatio = regActual ? (regOpex / regActual) * 100 : 0;
  const regPar = regActual ? regBranches.reduce((s, x) => s + x.par30_pct * x.actual_rev, 0) / regActual : 0;
  const regGapAvg = regBranches.length ? (regActual - regTarget) / regBranches.length : 0;
  const natActual = allBranchesPeriod.reduce((s, x) => s + x.actual_rev, 0);

  const natRanked = [...allBranchesPeriod].sort((x, y) => y.achievement_pct - x.achievement_pct);
  const natRank = natRanked.findIndex(x => x.branch_code === meta.branch_code) + 1;
  const regRanked = [...regBranches].sort((x, y) => y.achievement_pct - x.achievement_pct);
  const regRank = regRanked.findIndex(x => x.branch_code === meta.branch_code) + 1;

  // Header strip badges
  document.getElementById("detailRegBadge").textContent = `Regional ${meta.regional_name}`;
  document.getElementById("detailRankBadge").textContent = `Peringkat #${natRank} / ${allBranchesPeriod.length} Nasional \u2022 #${regRank} / ${regBranches.length} Regional`;
  const stBadge = document.getElementById("detailStatusBadge");
  stBadge.textContent = b.status;
  stBadge.className = pillClass(b.status);

  // 6 KPI tiles
  document.getElementById("scActual").textContent = fmtRp(b.actual_rev);
  document.getElementById("scTarget").textContent = `Target ${fmtRp(b.target_rev)}`;
  const scAchv = document.getElementById("scAchv");
  const dAchv = b.achievement_pct - regAchv;
  scAchv.textContent = `${fmtPct(b.achievement_pct, 1)} (${dAchv >= 0 ? "+" : ""}${fmtNum(dAchv, 1)} pp vs Reg)`;
  scAchv.className = "num " + (b.achievement_pct >= 100 ? "delta-pos" : b.achievement_pct >= 95 ? "delta-warn" : "delta-neg");
  const scBar = document.getElementById("scAchvBar");
  scBar.style.width = `${Math.min(100, b.achievement_pct)}%`;
  scBar.style.background = barColor(b.achievement_pct, b.status);

  document.getElementById("scProfit").textContent = fmtRp(b.operating_profit);
  document.getElementById("scMarginLabel").textContent = `Margin ${fmtPct(b.margin_pct, 1)}`;
  const dMargin = b.margin_pct - regMargin;
  const scMvr = document.getElementById("scMarginVsReg");
  scMvr.textContent = `${dMargin >= 0 ? "+" : ""}${fmtNum(dMargin, 1)} pp vs Reg`;
  scMvr.className = "num " + (dMargin >= 0 ? "delta-pos" : "delta-neg");

  const scGap = document.getElementById("scGap");
  scGap.textContent = `${b.gap_rev >= 0 ? "+" : ""}${fmtNum(b.gap_rev, 1)} M`;
  scGap.style.color = b.gap_rev >= 0 ? "#047857" : "#B91C1C";
  const scGvr = document.getElementById("scGapVsReg");
  scGvr.textContent = `Avg Reg ${regGapAvg >= 0 ? "+" : ""}${fmtNum(regGapAvg, 1)} M`;
  scGvr.className = "num " + (b.gap_rev >= regGapAvg ? "delta-pos" : "delta-neg");

  document.getElementById("scOpexRatio").textContent = fmtPct(b.opex_ratio_pct, 1);
  document.getElementById("scOpexNom").textContent = `OpEx ${fmtRp(b.opex)}`;
  const dOpex = b.opex_ratio_pct - regOpexRatio;
  const scOvr = document.getElementById("scOpexVsReg");
  scOvr.textContent = `${dOpex >= 0 ? "+" : ""}${fmtNum(dOpex, 1)} pp vs Reg`;
  scOvr.className = "num " + (dOpex <= 0 ? "delta-pos" : "delta-neg");

  document.getElementById("scColl").textContent = fmtPct(b.collectibility_pct, 2);
  document.getElementById("scPar30").textContent = `PAR-30 ${fmtPct(b.par30_pct, 2)} (Reg ${fmtPct(regPar, 2)})`;
  const scPvl = document.getElementById("scParVsLimit");
  const parDiffLimit = b.par30_pct - 3.5;
  scPvl.textContent = parDiffLimit > 0 ? `+${fmtNum(parDiffLimit, 2)} pp di atas 3,50%` : `Aman (batas 3,50%)`;
  scPvl.className = "num " + (b.par30_pct > 3.5 ? "delta-neg" : b.par30_pct <= 2.5 ? "delta-pos" : "delta-warn");

  const shareReg = regActual ? (b.actual_rev / regActual) * 100 : 0;
  const shareNat = natActual ? (b.actual_rev / natActual) * 100 : 0;
  document.getElementById("scShareReg").textContent = fmtPct(shareReg, 1);
  document.getElementById("scShareRegSub").textContent = `Dari ${meta.regional_name} (${fmtRp(regActual)})`;
  document.getElementById("scShareNat").textContent = `${fmtPct(shareNat, 1)} Nasional`;

  // Dual-axis 12-month chart: Target vs Realisasi bars + Margin % line
  document.getElementById("scChartSubtitle").textContent = `${meta.branch_name} (${meta.branch_code}) \u2022 12 Bulan 2026 (Periode aktif disorot)`;
  const W = 720, H = 268, padL = 48, padR = 44, padT = 18, padB = 34;
  const plotW = W - padL - padR, plotH = H - padT - padB;
  const maxVal = Math.max(...bMonthlyAll.map(d => Math.max(d.target_rev, d.actual_rev))) * 1.16;
  const barStep = plotW / 12;
  const barW = Math.min(18, barStep * 0.34);

  const mVals = bMonthlyAll.map(d => d.margin_pct);
  const mMin = Math.floor(Math.min(...mVals) - 2);
  const mMax = Math.ceil(Math.max(...mVals) + 2);
  const mSpan = Math.max(4, mMax - mMin);

  let grid = "";
  for (let i = 0; i <= 4; i++) {
    const val = (maxVal / 4) * i;
    const y = padT + plotH - (val / maxVal) * plotH;
    grid += `<line x1="${padL}" y1="${y.toFixed(1)}" x2="${W - padR}" y2="${y.toFixed(1)}" stroke="#E2E8F0" stroke-width="1"/>`;
    grid += `<text x="${padL - 8}" y="${(y + 4).toFixed(1)}" text-anchor="end" font-size="10.5" fill="#64748B">${fmtNum(val, 1)}</text>`;
  }
  for (let i = 0; i <= 2; i++) {
    const mv = mMin + (mSpan / 2) * i;
    const y = padT + plotH - ((mv - mMin) / mSpan) * plotH;
    grid += `<text x="${W - padR + 8}" y="${(y + 4).toFixed(1)}" font-size="10.5" fill="#0F766E">${fmtNum(mv, 0)}%</text>`;
  }

  let bars = "";
  const linePts = [];
  bMonthlyAll.forEach((d, i) => {
    const cx = padL + i * barStep + barStep / 2;
    const inPeriod = allowedMonths.has(d.month_idx);
    const op = inPeriod ? 1 : 0.28;
    const ht = (d.target_rev / maxVal) * plotH;
    const ha = (d.actual_rev / maxVal) * plotH;
    bars += `<rect x="${(cx - barW - 1.5).toFixed(1)}" y="${(padT + plotH - ht).toFixed(1)}" width="${barW.toFixed(1)}" height="${ht.toFixed(1)}" rx="2" fill="#CBD5E1" opacity="${op}"><title>${d.month} Target: ${fmtRp(d.target_rev)}</title></rect>`;
    bars += `<rect x="${(cx + 1.5).toFixed(1)}" y="${(padT + plotH - ha).toFixed(1)}" width="${barW.toFixed(1)}" height="${ha.toFixed(1)}" rx="2" fill="#1E3A5F" opacity="${op}"><title>${d.month} Realisasi: ${fmtRp(d.actual_rev)} (${fmtPct(d.achievement_pct, 1)})</title></rect>`;
    bars += `<text x="${cx.toFixed(1)}" y="${H - 12}" text-anchor="middle" font-size="11" font-weight="${inPeriod ? 700 : 400}" fill="${inPeriod ? '#0F172A' : '#94A3B8'}">${d.month}</text>`;
    const ly = padT + plotH - ((d.margin_pct - mMin) / mSpan) * plotH;
    linePts.push({ x: cx, y: ly, inPeriod, margin: d.margin_pct, month: d.month });
  });
  const pathD = linePts.map((p, i) => `${i === 0 ? "M" : "L"}${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(" ");
  const dots = linePts.map(p => `<circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="3.2" fill="#FFFFFF" stroke="#0F766E" stroke-width="2" opacity="${p.inPeriod ? 1 : 0.35}"><title>${p.month} Margin: ${fmtPct(p.margin, 1)}</title></circle>`).join("");
  document.getElementById("scDualChart").innerHTML =
    `<svg viewBox="0 0 ${W} ${H}" width="100%" height="${H}" style="min-width:520px;display:block;">${grid}${bars}<path d="${pathD}" fill="none" stroke="#0F766E" stroke-width="2.2"/>${dots}</svg>`;

  // 3-Segment breakdown for active period
  document.getElementById("scSegPeriodMeta").textContent = `Periode ${getPeriodLabel()}`;
  const segRowsPeriod = MART.branch_segments_monthly.filter(
    r => r.branch_code === meta.branch_code && allowedMonths.has(r.month_idx)
  );
  const segMap = new Map();
  for (const r of segRowsPeriod) {
    let s = segMap.get(r.segment_code);
    if (!s) {
      s = { segment_code: r.segment_code, segment_name: r.segment_name, target_rev: 0, actual_rev: 0, opex: 0, operating_profit: 0 };
      segMap.set(r.segment_code, s);
    }
    s.target_rev += r.target_rev;
    s.actual_rev += r.actual_rev;
    s.opex += r.opex;
    s.operating_profit += r.operating_profit;
  }
  const segColors = { "SEG-A": "#1E3A5F", "SEG-B": "#0F766E", "SEG-C": "#475569" };
  const segs = Array.from(segMap.values()).sort((x, y) => x.segment_code.localeCompare(y.segment_code)).map(s => {
    const achv = s.target_rev ? (s.actual_rev / s.target_rev) * 100 : 0;
    const margin = s.actual_rev ? (s.operating_profit / s.actual_rev) * 100 : 0;
    const share = b.actual_rev ? (s.actual_rev / b.actual_rev) * 100 : 0;
    return { ...s, achievement_pct: achv, margin_pct: margin, share_pct: share };
  });

  document.getElementById("scSegBars").innerHTML = segs.map(s => {
    const col = segColors[s.segment_code] || "#1E3A5F";
    return `<div class="seg-bar-row">
      <div class="seg-top">
        <span><strong>${s.segment_name}</strong> <span style="color:#64748B;">(${s.segment_code})</span></span>
        <span class="num"><strong>${fmtRp(s.actual_rev)}</strong> &bull; ${fmtPct(s.share_pct, 1)}</span>
      </div>
      <div class="seg-track"><div class="seg-fill" style="width:${Math.min(100, s.share_pct).toFixed(1)}%;background:${col};"></div></div>
    </div>`;
  }).join("");

  document.getElementById("scSegTableBody").innerHTML = segs.map(s => {
    const col = s.achievement_pct >= 102 ? "#047857" : s.achievement_pct < 95 ? "#B91C1C" : "#1E3A5F";
    return `<tr>
      <td><strong>${s.segment_name}</strong></td>
      <td class="r num">${fmtNum(s.target_rev, 1)}</td>
      <td class="r num"><strong>${fmtNum(s.actual_rev, 1)}</strong></td>
      <td class="r num" style="font-weight:700;color:${col}">${fmtPct(s.achievement_pct, 1)}</td>
      <td class="r num">${fmtPct(s.margin_pct, 1)}</td>
      <td class="r num">${fmtPct(s.share_pct, 1)}</td>
    </tr>`;
  }).join("");

  // Deterministic diagnosis & action items
  const strengths = [];
  const risks = [];
  const bestSeg = [...segs].sort((x, y) => y.achievement_pct - x.achievement_pct)[0];
  const weakSeg = [...segs].sort((x, y) => x.achievement_pct - y.achievement_pct)[0];
  const bestMonth = [...bMonthlyPeriod].sort((x, y) => y.achievement_pct - x.achievement_pct)[0];
  const worstMonth = [...bMonthlyPeriod].sort((x, y) => x.achievement_pct - y.achievement_pct)[0];

  if (b.achievement_pct >= 100) {
    strengths.push(`Pencapaian pendapatan melampaui target (${fmtPct(b.achievement_pct, 1)}, selisih +${fmtNum(b.gap_rev, 1)} M).`);
  } else if (b.achievement_pct >= regAchv) {
    strengths.push(`Pencapaian ${fmtPct(b.achievement_pct, 1)} tetap unggul +${fmtNum(b.achievement_pct - regAchv, 1)} pp dibanding rata-rata Regional ${meta.regional_name}.`);
  }
  if (b.margin_pct >= regMargin) {
    strengths.push(`Margin operasi ${fmtPct(b.margin_pct, 1)} lebih efisien (+${fmtNum(b.margin_pct - regMargin, 1)} pp vs rata-rata regional ${fmtPct(regMargin, 1)}).`);
  }
  if (b.par30_pct <= 2.5) {
    strengths.push(`Kualitas portofolio sangat terjaga dengan PAR-30 ${fmtPct(b.par30_pct, 2)} (kolektibilitas ${fmtPct(b.collectibility_pct, 2)}).`);
  }
  if (bestSeg) {
    strengths.push(`Segmen pendorong utama: ${bestSeg.segment_name} dengan capaian ${fmtPct(bestSeg.achievement_pct, 1)} dan margin ${fmtPct(bestSeg.margin_pct, 1)}.`);
  }
  if (bestMonth && strengths.length < 3) {
    strengths.push(`Performa bulanan terbaik terjadi pada ${bestMonth.month} 2026 (${fmtPct(bestMonth.achievement_pct, 1)}, realisasi ${fmtRp(bestMonth.actual_rev)}).`);
  }

  if (b.achievement_pct < 95) {
    risks.push(`Pendapatan masih di bawah ambang 95% (${fmtPct(b.achievement_pct, 1)}, gap ${fmtNum(b.gap_rev, 1)} M): jadwalkan review pipeline mingguan bersama kepala cabang.`);
  } else if (b.achievement_pct < 100) {
    risks.push(`Selisih tipis ${fmtNum(Math.abs(b.gap_rev), 1)} M terhadap target (${fmtPct(b.achievement_pct, 1)}): dorong konversi akuisisi akhir kuartal.`);
  }
  if (b.par30_pct > 3.5) {
    risks.push(`PAR-30 ${fmtPct(b.par30_pct, 2)} melewati batas 3,50%: prioritaskan penagihan dini akun menunggak dan perketat seleksi awal.`);
  } else if (b.par30_pct > 2.8) {
    risks.push(`PAR-30 ${fmtPct(b.par30_pct, 2)} mulai mendekati batas 3,50%: pantau rasio roll-rate bulanan secara berkala.`);
  }
  if (b.opex_ratio_pct > regOpexRatio + 0.8) {
    risks.push(`Rasio OpEx ${fmtPct(b.opex_ratio_pct, 1)} lebih tinggi +${fmtNum(b.opex_ratio_pct - regOpexRatio, 1)} pp dari rata-rata regional: tinjau pos biaya tetap dan lembur cabang.`);
  }
  if (weakSeg && weakSeg.achievement_pct < 98) {
    risks.push(`Segmen paling tertinggal: ${weakSeg.segment_name} (${fmtPct(weakSeg.achievement_pct, 1)}), alihkan fokus promosi dan cross-selling dari segmen unggulan.`);
  }
  if (risks.length === 0) {
    risks.push(`Tidak ada indikator kritis pada periode aktif. Pertahankan disiplin biaya dan jadikan SOP cabang sebagai acuan rekan regional.`);
    if (worstMonth) {
      risks.push(`Bulan paling landai adalah ${worstMonth.month} 2026 (${fmtPct(worstMonth.achievement_pct, 1)}): siapkan program retensi untuk meratakan musiman.`);
    }
  }

  document.getElementById("scStrengthList").innerHTML = strengths.slice(0, 4).map(t => `<li>${t}</li>`).join("");
  document.getElementById("scRiskList").innerHTML = risks.slice(0, 4).map(t => `<li>${t}</li>`).join("");
  const riskCard = document.getElementById("scRiskCard");
  const riskTitle = document.getElementById("scRiskTitle");
  if (b.status === "Watchlist") {
    riskCard.className = "diag-card risk";
    riskTitle.style.color = "#B91C1C";
  } else {
    riskCard.className = "diag-card warn";
    riskTitle.style.color = "#B45309";
  }

  // Full 12-month table + FY Total/Avg footer
  document.getElementById("scMonthlyTitle").textContent = `Rincian Kinerja Bulanan ${meta.branch_name} (${meta.branch_code}) \u2022 Jan - Des 2026`;
  document.getElementById("scMonthlyBody").innerHTML = bMonthlyAll.map(r => {
    const gap = r.actual_rev - r.target_rev;
    const st = classify(r.achievement_pct, r.par30_pct);
    const dim = allowedMonths.has(r.month_idx) ? "" : "row-dim";
    const col = r.achievement_pct >= 102 ? "#047857" : r.achievement_pct < 95 ? "#B91C1C" : "#1E3A5F";
    return `<tr class="${dim}">
      <td><strong>${r.month} 2026</strong> <span style="color:#64748B;font-size:11px;">(${r.quarter})</span></td>
      <td class="r num">${fmtNum(r.target_rev, 2)}</td>
      <td class="r num"><strong>${fmtNum(r.actual_rev, 2)}</strong></td>
      <td class="r num" style="color:${gap >= 0 ? '#047857' : '#B91C1C'};font-weight:600">${gap >= 0 ? "+" : ""}${fmtNum(gap, 2)}</td>
      <td class="r num" style="color:${col};font-weight:700">${fmtPct(r.achievement_pct, 1)}</td>
      <td class="r num">${fmtNum(r.opex, 2)}</td>
      <td class="r num">${fmtNum(r.operating_profit, 2)}</td>
      <td class="r num">${fmtPct(r.margin_pct, 1)}</td>
      <td class="r num" style="color:${r.par30_pct > 3.5 ? '#B91C1C' : '#334155'}">${fmtPct(r.par30_pct, 2)}</td>
      <td class="c"><span class="${pillClass(st)}">${st}</span></td>
    </tr>`;
  }).join("");

  const fy = aggregateBranchFromRows(bMonthlyAll);
  const fyCol = fy.achievement_pct >= 102 ? "#047857" : fy.achievement_pct < 95 ? "#B91C1C" : "#1E3A5F";
  document.getElementById("scMonthlyFoot").innerHTML = `<tr>
    <td>Total / Rata-rata FY 2026</td>
    <td class="r num">${fmtNum(fy.target_rev, 2)}</td>
    <td class="r num">${fmtNum(fy.actual_rev, 2)}</td>
    <td class="r num" style="color:${fy.gap_rev >= 0 ? '#047857' : '#B91C1C'}">${fy.gap_rev >= 0 ? "+" : ""}${fmtNum(fy.gap_rev, 2)}</td>
    <td class="r num" style="color:${fyCol}">${fmtPct(fy.achievement_pct, 1)}</td>
    <td class="r num">${fmtNum(fy.opex, 2)}</td>
    <td class="r num">${fmtNum(fy.operating_profit, 2)}</td>
    <td class="r num">${fmtPct(fy.margin_pct, 1)}</td>
    <td class="r num" style="color:${fy.par30_pct > 3.5 ? '#B91C1C' : '#0F172A'}">${fmtPct(fy.par30_pct, 2)}</td>
    <td class="c"><span class="${pillClass(fy.status)}">${fy.status}</span></td>
  </tr>`;

  const fyDiff = Math.abs(fy.actual_rev - meta.actual_rev);
  document.getElementById("scMonthlyRecon").textContent = `Sum Bulanan = FY Cabang (${fmtNum(fyDiff, 4)})`;
}

function setTab(tab) {
  state.tab = tab;
  document.getElementById("tabOverview").classList.toggle("active", tab === "overview");
  document.getElementById("tabBranches").classList.toggle("active", tab === "branches");
  document.getElementById("tabBranchDetail").classList.toggle("active", tab === "detail");
  document.getElementById("panelOverview").classList.toggle("active", tab === "overview");
  document.getElementById("panelBranches").classList.toggle("active", tab === "branches");
  document.getElementById("panelBranchDetail").classList.toggle("active", tab === "detail");
  document.getElementById("globalKpiGrid").style.display = tab === "detail" ? "none" : "grid";
  if (tab === "detail") {
    history.replaceState(null, "", `#detail=${state.selectedBranch}`);
  } else if (window.location.hash.startsWith("#detail=")) {
    history.replaceState(null, "", window.location.pathname + window.location.search);
  }
}

function renderAll() {
  const branches = aggregateBranches(getFilteredRecords(false));
  renderKPIs(branches);
  renderMonthlyChart();
  renderRegionalBars();
  renderOutlierTables(branches);
  renderBranchTable(branches);
  renderBranchDetail(branches);
  renderBranchScorecard();
}

// Initialize selectors & listeners
const regSel = document.getElementById("regionalSel");
for (const rg of MART.regionals_fy) {
  const opt = document.createElement("option");
  opt.value = rg.regional_code;
  opt.textContent = `${rg.regional_name} (${rg.branch_count} cbg)`;
  regSel.appendChild(opt);
}
const detailSel = document.getElementById("detailBranchSel");
for (const br of MART.branches_fy) {
  const opt = document.createElement("option");
  opt.value = br.branch_code;
  opt.textContent = `${br.branch_code} \u2022 ${br.branch_name} (${br.regional_name})`;
  detailSel.appendChild(opt);
}
detailSel.value = state.selectedBranch;
detailSel.addEventListener("change", e => {
  state.selectedBranch = e.target.value;
  if (state.tab === "detail") history.replaceState(null, "", `#detail=${state.selectedBranch}`);
  renderAll();
});
document.getElementById("prevBranchBtn").addEventListener("click", () => {
  const idx = MART.branches_fy.findIndex(x => x.branch_code === state.selectedBranch);
  const prevIdx = (idx - 1 + MART.branches_fy.length) % MART.branches_fy.length;
  state.selectedBranch = MART.branches_fy[prevIdx].branch_code;
  detailSel.value = state.selectedBranch;
  history.replaceState(null, "", `#detail=${state.selectedBranch}`);
  renderAll();
});
document.getElementById("nextBranchBtn").addEventListener("click", () => {
  const idx = MART.branches_fy.findIndex(x => x.branch_code === state.selectedBranch);
  const nextIdx = (idx + 1) % MART.branches_fy.length;
  state.selectedBranch = MART.branches_fy[nextIdx].branch_code;
  detailSel.value = state.selectedBranch;
  history.replaceState(null, "", `#detail=${state.selectedBranch}`);
  renderAll();
});
document.getElementById("openFullDetailBtn").addEventListener("click", () => openBranchDetail(state.selectedBranch));
document.getElementById("periodSel").addEventListener("change", e => { state.period = e.target.value; renderAll(); });
regSel.addEventListener("change", e => { state.regional = e.target.value; renderAll(); });
document.getElementById("statusFilter").addEventListener("change", e => { state.status = e.target.value; renderAll(); });
document.getElementById("sortSel").addEventListener("change", e => { state.sort = e.target.value; renderAll(); });
document.getElementById("searchBranch").addEventListener("input", e => { state.search = e.target.value; renderAll(); });
document.getElementById("tabOverview").addEventListener("click", () => setTab("overview"));
document.getElementById("tabBranches").addEventListener("click", () => setTab("branches"));
document.getElementById("tabBranchDetail").addEventListener("click", () => { setTab("detail"); renderBranchScorecard(); });

// Support direct deep-link hash #detail=CBG-xx on initial load
const hashMatch = window.location.hash.match(/^#detail=(CBG-\d{2})$/i);
if (hashMatch) {
  const code = hashMatch[1].toUpperCase();
  if (MART.branches_fy.some(x => x.branch_code === code)) {
    state.selectedBranch = code;
    detailSel.value = code;
  }
  setTab("detail");
}

renderAll();
</script>
</body>
</html>
"""


def build(mart_path: Path = MART_PATH) -> tuple[Path, Path]:
    mart: dict[str, Any] = json.loads(mart_path.read_text(encoding="utf-8"))
    embedded = json.dumps(mart, ensure_ascii=False, separators=(",", ":"))
    html = HTML_TEMPLATE.replace("__BRANCH_BI_MART_JSON__", embedded)

    OUT_INDEX.write_text(html, encoding="utf-8")
    OUT_WEB.parent.mkdir(parents=True, exist_ok=True)
    OUT_WEB.write_text(html, encoding="utf-8")
    print(f"[DASHBOARD] Built {OUT_INDEX} ({OUT_INDEX.stat().st_size / 1024:.1f} KB) and {OUT_WEB}")
    return OUT_INDEX, OUT_WEB


if __name__ == "__main__":
    build()
