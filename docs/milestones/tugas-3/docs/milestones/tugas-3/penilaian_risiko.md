# Penilaian Risiko dan Keterbatasan

| Aspek | Risiko / pihak terdampak | Pengendalian | Risiko sisa |
|---|---|---|---|
| Privasi | Identitas pedagang atau individu terungkap | Gunakan data agregat tanpa identitas; tidak menambah atribut pribadi | Rendah |
| Keamanan | Perubahan snapshot dan hasil tidak konsisten; kelompok dan pengguna hasil | Simpan raw tanpa perubahan, periksa SHA-256, dokumentasikan dependensi | Rendah |
| Bias | Cakupan survei dan 12 bulan tidak mewakili semua pasar atau periode; masyarakat/pedagang | Nyatakan batas cakupan, jangan generalisasi | Sedang |
| Fairness | Galat berbeda antar kategori; pengguna informasi harga | Laporkan MAE/RMSE per kategori, bukan hanya rata-rata | Sedang |
| Penyalahgunaan | Prediksi dianggap harga pasti atau sebab-akibat; masyarakat/pedagang | Sajikan evaluasi historis, hindari rekomendasi transaksi tanpa data tambahan | Sedang |
| Redistribusi | Izin belum terkonfirmasi; penerbit dan kelompok | Jangan sebarkan raw/processed atau tabel deret rinci; cantumkan sumber | Rendah dengan kontrol |

Tiga bulan testing dan 12 bulan per kategori belum cukup untuk menilai stabilitas model jangka panjang atau pola musiman tahunan. Tidak ada data stok, distribusi, produksi, konsumsi, atau kebijakan; hasil bukan bukti kausal. Pengembangan dapat memperpanjang periode data dan menguji metode pada lebih banyak fold.
