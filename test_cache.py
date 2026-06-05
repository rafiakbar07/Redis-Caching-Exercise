import time
from weather_api import get_weather, get_cache_ttl, clear_cache

print("=" * 50)
print("   Redis Caching Test - Weather API")
print("=" * 50)

# Pastikan cache kosong dulu
clear_cache("Jakarta")
print()

# ============ FIRST CALL ============
print(">>> FIRST CALL (Cache Miss - Lambat)")
start = time.time()
result1 = get_weather("Jakarta")
time1 = time.time() - start

print(f"    Hasil  : {result1}")
print(f"    Waktu  : {time1:.2f}s")
print(f"    Source : {result1['source']}")
ttl = get_cache_ttl("Jakarta")
print(f"    Cache TTL: {ttl} detik")
print()

# ============ SECOND CALL ============
print(">>> SECOND CALL (Cache Hit - Cepat)")
start = time.time()
result2 = get_weather("Jakarta")
time2 = time.time() - start

print(f"    Hasil  : {result2}")
print(f"    Waktu  : {time2:.2f}s")
print(f"    Source : {result2['source']}")
ttl = get_cache_ttl("Jakarta")
print(f"    Cache TTL: {ttl} detik")
print()

# ============ THIRD CALL ============
print(">>> THIRD CALL (Cache Hit - Masih Cepat)")
start = time.time()
result3 = get_weather("Jakarta")
time3 = time.time() - start

print(f"    Waktu  : {time3:.2f}s")
print(f"    Source : {result3['source']}")
print()

# ============ SUMMARY ============
print("=" * 50)
print("   HASIL PERBANDINGAN")
print("=" * 50)
print(f"First call  (API)   : {time1:.2f}s  ← Lambat (API call)")
print(f"Second call (Cache) : {time2:.4f}s ← Cepat  (dari Redis)")
print(f"Third call  (Cache) : {time3:.4f}s ← Cepat  (dari Redis)")

improvement = time1 / time2 if time2 > 0 else 0
print(f"\nPerforma Cache: {improvement:.0f}x lebih cepat!")
print()

# ============ AFTER EXPIRE SIMULATION ============
print("=" * 50)
print("   SIMULASI SETELAH CACHE EXPIRE (5 menit)")
print("=" * 50)
print("Setelah 5 menit, Redis otomatis menghapus cache.")
print("Panggilan berikutnya akan lambat lagi (~2 detik).")
print("Ini karena Redis menggunakan TTL (Time To Live).")
print()
print("Redis Commands yang digunakan:")
print("  SET    weather:jakarta '{...}'  → Simpan data")
print("  EXPIRE weather:jakarta 300      → Set TTL 5 menit")
print("  GET    weather:jakarta          → Ambil data")
print("  TTL    weather:jakarta          → Cek sisa waktu")
print("  DEL    weather:jakarta          → Hapus cache")