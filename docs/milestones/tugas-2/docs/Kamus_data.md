# Kamus data dan cleaning
| Variabel | Tipe | Satuan/keterangan |
|---|---|---|
| Tanggal | date | Label tanggal sumber, bukan tanggal transaksi |
| Bulan | YYYY-MM | Indeks bulanan |
| Kategori_Minyak | string | Curah, Kemasan Bermerk 1, Kemasan Bermerk 2 (nama lengkap sesuai sumber) |
| Harga | integer | Rp/liter; target peramalan |

Grain: kategori–bulan pada agregat Jawa Barat. Kunci: Bulan + Kategori_Minyak. Input wide: kolom No dan Komoditas (Rp), 12 kolom tanggal; 4 baris isi termasuk ringkasan. Tidak ada missing/duplikat; baris ringkasan dikeluarkan, bukan dihapus dari raw. Hapus koma ribuan, parse tanggal hari/bulan/tahun, melt ke long, cek 36 kunci unik dan 12 bulan tiap kategori. Satu outlier IQR kemasan 1 dipertahankan karena tidak terbukti salah. Tidak ada imputasi. Tidak ada perubahan skema yang diuji antarversi karena satu snapshot.
