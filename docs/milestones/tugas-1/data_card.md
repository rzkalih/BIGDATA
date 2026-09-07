# Data Card: Harga Minyak Goreng Jawa Barat (PIHPS 2025)

## 1. Overview Dataset
- **Nama Dataset:** Data Harga Minyak Goreng Pasar Tradisional Provinsi Jawa Barat
- **Penerbit:** Bank Indonesia (Pusat Informasi Harga Pangan Strategis - PIHPS)
- **URL/DOI:** https://www.bi.go.id/hargapangan/
- **Lisensi:** Open Public Data / Lisensi Informasi Publik Bank Indonesia
- **Periode Data:** 1 Januari 2025 - 31 Desember 2025
- **Frekuensi Data:** Bulan

## 2. Cakupan & Spesifikasi
- **Cakupan Spasial:** Kabupaten dan Kota di Provinsi Jawa Barat
- **Cakupan Komoditas:** 
  - Minyak Goreng Curah
  - Minyak Goreng Kemasan Bermerek 1
  - Minyak Goreng Kemasan Bermerek 2

## 3. Struktur Atribut
| Atribut | Tipe Data | Deskripsi |
| :--- | :--- | :--- |
| `Tanggal` | Date (YYYY-MM-DD) | Tanggal pencatatan harga |
| `Kabupaten_Kota` | String | Nama daerah di Jawa Barat |
| `Kategori_Minyak` | String | Varian/jenis minyak goreng |
| `Harga` | Integer (Rp) | **Target Variable**: Rata-rata harga jual per liter |

## 4. Catatan Etika & Limitasi
- **Bias:** Terdapat kekosongan data pada akhir pekan dan hari libur nasional.
- **Privasi:** Data bersifat agregat publik, tidak memuat Personally Identifiable Information (PII).
- **Penggunaan:** Bebas didistribusikan untuk keperluan riset akademis dengan menyertakan atribusi sumber PIHPS Bank Indonesia.
