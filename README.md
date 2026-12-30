# branch-performance-bi-demo

Dashboard manajemen dan monitoring kinerja cabang berbasis HTML interaktif offline (zero external CDN, tanpa server backend) dengan **100% data sintetis fiktif** (`PT Nusantara Sejahtera Fiktif Tbk` / NSFT).

- **Live Demo:** https://nandazerlian.github.io/branch-performance-bi-demo/
- **Skala Simulasi:** 5 Regional x 15 Cabang x 12 Bulan (FY 2026)
- **Kontrol Kualitas:** Rekonsiliasi otomatis 3 tingkat (`15 Cabang = 5 Regional = Total Manajemen`, selisih `0,0000`)

![Preview Dashboard Manajemen dan Cabang](assets/branch_bi_preview.png)

## Fitur Utama

1. **Overview Manajemen**
   - 5 KPI konsolidasi (`Realisasi Pendapatan`, `Laba Operasi & Margin`, `Gap vs Target`, `Kualitas Kolektibilitas / PAR-30`, dan `Komposisi Cabang`).
   - Grafik tren bulanan Target vs Realisasi dan `% Pencapaian` (SVG lokal, tanpa library CDN).
   - Breakdown pencapaian 5 regional dengan filter klik cepat serta tabel outlier **Top 3** dan **Watchlist**.
2. **Monitoring 15 Cabang**
   - Pencarian, filter per Regional & Status (`Top Performer`, `On Track`, `Watchlist`), serta pengurutan metrik.
   - Panel **Detail Cabang** interaktif dengan tren 12 bulan untuk drill-down cepat.

## Cara Menjalankan di Lokal

```powershell
python run_all.py
pytest -v tests
```

File HTML siap pakai terbentuk di `index.html` dan `web/branch_performance_bi.html`.
