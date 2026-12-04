# Uji reproduksibilitas
Tanggal uji teknis: 4 Desember 2026. Python 3.13.5, pandas 2.2.3, NumPy 2.3.5, matplotlib 3.10.8, openpyxl 3.1.5. Kode dijalankan ulang dari direktori baru tanpa data olahan atau keluaran awal memakai lingkungan Python yang sudah tersedia. Percobaan venv tanpa instalasi dependensi gagal karena pandas belum tersedia; README mencantumkan instalasi requirements sebelum eksekusi. Instalasi dari internet belum diuji.

Hasil: 13 CSV (12 tabel dan satu data olahan) identik byte demi byte antara eksekusi awal dan uji ulang. MAE/RMSE testing naïve 33,33/57,74; MA(2) 66,67/100,69. Perbaikan kompatibilitas: matplotlib Agg dan penggunaan tick_labels pada boxplot. Tidak diperlukan seed acak.

## Uji mandiri anggota lain (belum dilakukan)
Penguji: Rizki Ali Hamdani (rencana). Tanggal, perangkat/OS, versi Python, hasil instalasi, checksum, MAE/RMSE, masalah, tindakan perbaikan: diisi setelah mengikuti README pada lingkungan baru. Status: belum diverifikasi oleh anggota lain. Jangan menyatakan lulus sebelum pengujian nyata.

## Pemeriksaan paket upload
Kode pada paket Tugas 1–4 diuji kembali di direktori baru setelah seluruh overlay digabung. Hasil 13 CSV identik dengan keluaran acuan. Simulasi staging Git memastikan file Excel, CSV olahan, fitur dan prediksi rinci serta grafik deret harga tidak masuk staging. Pengujian ini menggunakan dependensi yang sudah tersedia, bukan pengujian mandiri pada perangkat Rizki.

### Formulir hasil uji anggota lain
| Pemeriksaan | Hasil aktual |
|---|---|
| Nama dan tanggal | Belum diuji |
| Sistem operasi dan Python | Belum diuji |
| Instalasi requirements | Belum diuji |
| SHA-256 input sesuai acuan | Belum diuji |
| 36 observasi; null dan duplikasi 0 | Belum diuji |
| MAE/RMSE naïve dan MA(2) | Belum diuji |
| Kendala dan perbaikan | Belum diuji |
| Kesimpulan uji | Belum diuji |
