# Analisis Harga Minyak Goreng Jawa Barat 2025

Proyek akhir Pengantar Big Data, Kelompok 1 (Salman Al Farisi dan Rizki Ali Hamdani). Studi deskriptif dan prediksi satu bulan ke depan berdasarkan laporan bulanan PIHPS Nasional. Tiga kategori, 36 observasi.

## Cara menjalankan dari awal (Windows PowerShell)

1. Clone repositori, masuk ke folder proyek. Gunakan Python 3.13 (pengujian lokal: 3.13.5).
2. Siapkan lingkungan baru dan dependensi:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

3. Unduh Excel sesuai filter pada [data/README.md](data/README.md) dan simpan tanpa mengubah isi di `data/raw/`. Jika nama file berbeda, sesuaikan argumen path.

```powershell
.\.venv\Scripts\python.exe src/analisis.py "data/raw/Tabel Harga Berdasarkan Daerah (1).xlsx"
.\.venv\Scripts\python.exe src/model.py
```

Untuk macOS/Linux gunakan `python3.13 -m venv .venv`, lalu `.venv/bin/python` sebagai pengganti executable Windows. Kode dapat dijalankan dari direktori lain dengan path file input yang tepat; keluaran selalu relatif terhadap root proyek.

## Hasil acuan
- 36 observasi, tanpa missing value atau duplikasi kunci.
- CV curah 2,42%; kemasan 1 0,87%; kemasan 2 0,85%.
- Training Jan–Jun (pemeriksaan Apr–Jun), validation Jul–Sep, testing Okt–Des 2025. Model deterministik, tanpa seed acak.
- MAE validasi naïve 127,78 dan MA(2) 172,22; MA(2) mengungguli MA(3), tetapi tidak mengungguli baseline.
- MAE/RMSE testing naïve 33,33/57,74; MA(2) 66,67/100,69 Rp/liter.
- Bandingkan `tables/metrik.csv`, `tables/metrik_kategori.csv` dan checksum data dengan dokumentasi. Jika snapshot berbeda, jangan menimpa data acuan; catat perbedaan.

## Struktur
`src/` kode akuisisi lokal, cleaning, EDA, model; `data/` petunjuk sumber dan folder lokal; `tables/`, `figures/` hasil; `article/` artikel; `docs/` kamus data, keputusan model, uji ulang; `presentation/` presentasi.

Data raw, processed, serta keluaran yang memuat kembali nilai mentah rinci diabaikan Git sampai izin redistribusi terkonfirmasi. Hasil agregat disajikan untuk pembelajaran. Jangan gunakan untuk keputusan harga tanpa validasi tambahan.

## Reproduksibilitas
Uji teknis di direktori kosong menggunakan dependensi yang tersedia menghasilkan CSV identik. Instalasi dependensi dari internet dan uji mandiri oleh anggota lain masih harus dilakukan; isi `docs/Uji_reproduksibilitas.md` setelah pengujian.

Lisensi MIT berlaku hanya pada kode yang dibuat untuk proyek, bukan data PIHPS, artikel, logo, atau materi pihak ketiga.

Repositori kelompok: https://github.com/rzkalih/BIGDATA. Riwayat milestone ada di `docs/milestones/`; proposal dan LICENSE yang sudah ada dipertahankan.
