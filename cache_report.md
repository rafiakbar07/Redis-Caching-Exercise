# Cache Report - Redis Caching Exercise

## 📋 Deskripsi
Implementasi caching menggunakan Redis untuk menyimpan hasil API call cuaca,
sehingga mengurangi response time dari ~2 detik menjadi < 0.01 detik.

---

## 🛠️ Setup

### Install Dependencies
pip install redis requests

### Jalankan Redis via Docker
docker-compose up -d

### Jalankan Test
python test_cache.py

---

## 📊 Hasil Test

First call  (API)   : 2.01s   ← Lambat (API call)
Second call (Cache) : 0.0021s ← Cepat  (dari Redis)
Third call  (Cache) : 0.0018s ← Cepat  (dari Redis)

Performa Cache: ~957x lebih cepat!

---

## 🔧 Redis Commands yang Digunakan

| Command | Contoh | Fungsi |
|---------|--------|--------|
| SET | SET weather:jakarta '{...}' | Menyimpan data ke Redis |
| GET | GET weather:jakarta | Mengambil data dari Redis |
| EXPIRE | EXPIRE weather:jakarta 300 | Set TTL 5 menit (300 detik) |
| TTL | TTL weather:jakarta | Cek sisa waktu cache |
| DEL | DEL weather:jakarta | Hapus cache manual |

---

## ❓ Jawaban Pertanyaan

### 1. Kenapa response time berbeda?
First call (~2 detik):
- Data belum ada di cache (Cache Miss)
- Harus memanggil API eksternal
- API membutuhkan waktu network + processing

Second call (~0.002 detik):
- Data sudah ada di cache (Cache Hit)
- Langsung ambil dari Redis (in-memory)
- Tidak perlu network call ke API eksternal

### 2. Apa keuntungan caching?
- Response time jauh lebih cepat (~1000x)
- Mengurangi beban server API eksternal
- Hemat biaya jika API berbayar
- Aplikasi tetap bisa melayani request meski API down
- Bisa melayani lebih banyak user dengan resource yang sama

### 3. Kapan sebaiknya TIDAK menggunakan cache?
- Data yang sering berubah (harga saham real-time)
- Data transaksi keuangan (harus selalu fresh)
- Data sensitif/personal yang tidak boleh di-share
- Jika query ke database sudah sangat cepat (< 10ms)
- Sistem yang memerlukan strong consistency

---

## 📁 Struktur Project

redis-caching-exercise/
├── weather_api.py       ← Kode utama + caching logic
├── test_cache.py        ← Script testing
├── docker-compose.yml   ← Redis via Docker
├── requirements.txt     ← Dependencies
└── cache_report.md      ← Dokumentasi ini