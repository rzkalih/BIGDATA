# Catatan akuisisi, profiling dan cleaning

Sumber, parameter, tanggal akses, versi dan checksum dicatat pada [data/README.md](../../../data/README.md). Kamus data tersedia di [docs/Kamus_data.md](../../Kamus_data.md).

| Pemeriksaan | Hasil |
|---|---|
| Workbook | 1 worksheet Sheet, A1:N5 |
| Data asli tanpa header | 4 baris × 14 kolom |
| Nilai harga kosong atau tanda - | 0 dari 48 nilai |
| Duplikasi baris asli | 0 |
| Kategori utama | 3; ringkasan dipisah |
| Data hasil transformasi | 36 baris × 4 kolom |
| Duplikasi kunci kategori–bulan | 0 |
| Missing value data utama | 0 |
| Harga nonpositif | 0 |
| Bulan per kategori | 12 |
| Outlier IQR | Curah 0, Kemasan 1 sebanyak 1, Kemasan 2 sebanyak 0 |
| Perubahan skema antarversi | Tidak dapat diuji dari satu snapshot |

Alur: salin Excel tanpa perubahan, periksa skema dan label, pisahkan ringkasan, melt kolom tanggal ke baris, normalisasi tanggal, hapus koma ribuan, ubah harga menjadi integer, bentuk Bulan, urutkan kategori dan bulan, lalu validasi kunci dan kecocokan nilai dengan sumber. Tidak ada imputasi atau penghapusan outlier. Integrasi dilakukan dengan menyusun tiga kategori pada indeks bulan yang sama; tidak ada penggabungan sumber tambahan. Data olahan disimpan di `data/processed/harga_minyak.csv`.

Selisih dan perubahan antarbulan, statistik deskriptif, IQR, moving average dan visualisasi dibuat oleh `src/analisis.py`. Tabel harga rinci dan grafik yang menampilkan seluruh deret tetap lokal; kode membuat kembali semua keluaran.
