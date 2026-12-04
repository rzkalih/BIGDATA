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
```

Untuk macOS/Linux gunakan `python3.13 -m venv .venv`, lalu `.venv/bin/python` sebagai pengganti executable Windows. Kode dapat dijalankan dari direktori lain dengan path file input yang tepat; keluaran selalu relatif terhadap root proyek.


## Hasil Tugas 2
- 36 observasi tanpa missing value atau duplikasi kunci.
- CV curah 2,42%; kemasan 1 0,87%; kemasan 2 0,85%.
- Statistik dan IQR tersedia di tables/; grafik ringkasan di figures/.
- Catatan cleaning dan draf artikel tersedia di docs/milestones/tugas-2/.

Raw dan processed serta tabel/grafik deret rinci tetap lokal hingga izin redistribusi terkonfirmasi. Kode menghasilkan ulang seluruh tabel dan grafik. LICENSE tidak mencakup data PIHPS.
