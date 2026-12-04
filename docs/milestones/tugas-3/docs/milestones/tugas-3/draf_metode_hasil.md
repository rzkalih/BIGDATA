# Metode Analitik dan Hasil

Prediksi deret waktu satu bulan ke depan menggunakan naïve (lag 1) sebagai baseline, dibandingkan moving average dua dan tiga bulan. Training Januari–Juni, validation Juli–September, testing Oktober–Desember 2025. Setiap fold menggunakan riwayat aktual sebelum bulan target. MAE validasi menentukan parameter; testing tidak dipakai untuk pemilihan model. Model deterministik, tanpa seed. Evaluasi menggunakan MAE dan RMSE dalam Rp/liter pada unit kategori–bulan.

Pada validasi, MAE naïve Rp127,78/liter, MA(2) Rp172,22/liter dan MA(3) Rp212,96/liter. MA(2) merupakan kandidat moving average terbaik, tetapi naïve menjadi metode terbaik keseluruhan. Pada testing, naïve memiliki MAE/RMSE Rp33,33/Rp57,74 per liter; MA(2) Rp66,67/Rp100,69 per liter. Curah memiliki galat terbesar pada kedua metode. Hasil terbatas pada periode pengujian dan tidak menjamin ketepatan di masa depan.

Tabel prediksi rinci dan fitur disimpan lokal, dihasilkan melalui `src/model.py`. Metrik keseluruhan, per kategori dan per fold disertakan di tables/.
