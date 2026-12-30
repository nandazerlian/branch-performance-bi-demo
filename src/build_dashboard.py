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
    .grid-2, .grid-equal, .branch-layout { grid-template-columns: 1fr; }
  }
  @media (max-width: 680px) {
    .kpi-grid { grid-template-columns: 1fr 1fr; }
    .topbar-inner, .filter-inner, main, footer { padding-left: 12px; padding-right: 12px; }
    .kpi-val { font-size: 17px; }
  }
  @media (max-width: 440px) {
    .kpi-grid { grid-template-columns: 1fr; }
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
  <section class="kpi-grid" aria-label="Ringkasan KPI">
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
      </div>
    </div>
  </div>
</main>

<footer>
  <div><strong>Clean-Room Portfolio Demo:</strong> 100% Data Sintetis Fiktif (PT Nusantara Sejahtera Fiktif Tbk / NSFT). Tidak memuat data internal perusahaan nyata.</div>
  <div><strong>Recon 3-Tier:</strong> 15 Cabang = 5 Regional = Total Manajemen (0,0000) &bull; Zero-Server Offline HTML</div>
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
      state.selectedBranch = tr.dataset.bcode;
      setTab("branches");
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

function setTab(tab) {
  state.tab = tab;
  document.getElementById("tabOverview").classList.toggle("active", tab === "overview");
  document.getElementById("tabBranches").classList.toggle("active", tab === "branches");
  document.getElementById("panelOverview").classList.toggle("active", tab === "overview");
  document.getElementById("panelBranches").classList.toggle("active", tab === "branches");
}

function renderAll() {
  const branches = aggregateBranches(getFilteredRecords(false));
  renderKPIs(branches);
  renderMonthlyChart();
  renderRegionalBars();
  renderOutlierTables(branches);
  renderBranchTable(branches);
  renderBranchDetail(branches);
}

// Initialize selectors & listeners
const regSel = document.getElementById("regionalSel");
for (const rg of MART.regionals_fy) {
  const opt = document.createElement("option");
  opt.value = rg.regional_code;
  opt.textContent = `${rg.regional_name} (${rg.branch_count} cbg)`;
  regSel.appendChild(opt);
}
document.getElementById("periodSel").addEventListener("change", e => { state.period = e.target.value; renderAll(); });
regSel.addEventListener("change", e => { state.regional = e.target.value; renderAll(); });
document.getElementById("statusFilter").addEventListener("change", e => { state.status = e.target.value; renderAll(); });
document.getElementById("sortSel").addEventListener("change", e => { state.sort = e.target.value; renderAll(); });
document.getElementById("searchBranch").addEventListener("input", e => { state.search = e.target.value; renderAll(); });
document.getElementById("tabOverview").addEventListener("click", () => setTab("overview"));
document.getElementById("tabBranches").addEventListener("click", () => setTab("branches"));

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
