import redis
import json
import time
import random

# Koneksi ke Redis
r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

CACHE_EXPIRY = 300  # 5 menit dalam detik


def get_weather_from_api(city):
    """Simulasi API call yang lambat"""
    time.sleep(2)  # Simulate slow API

    # Simulasi response (karena api.example.com tidak nyata)
    weather_data = {
        "city": city,
        "temperature": round(random.uniform(25, 35), 1),
        "humidity": random.randint(60, 90),
        "condition": random.choice(["Sunny", "Cloudy", "Rainy", "Partly Cloudy"]),
        "wind_speed": round(random.uniform(5, 20), 1),
        "source": "API"
    }
    return weather_data


def get_weather(city):
    """
    Get weather data dengan Redis caching.

    Flow:
    1. Cek cache di Redis
    2. Kalau ada (cache hit) → return dari cache
    3. Kalau tidak ada (cache miss) → call API, simpan ke cache, return
    """
    cache_key = f"weather:{city.lower()}"

    # STEP 1: Cek cache dulu (GET)
    cached_data = r.get(cache_key)

    if cached_data:
        # Cache HIT - return dari cache
        print(f"[CACHE HIT] Data '{city}' ditemukan di Redis")
        result = json.loads(cached_data)
        result["source"] = "Cache"
        return result

    # Cache MISS - call API
    print(f"[CACHE MISS] Data '{city}' tidak ada di cache, memanggil API...")
    weather_data = get_weather_from_api(city)

    # STEP 2: Simpan ke Redis dengan EXPIRE 5 menit (SET + EXPIRE)
    r.set(cache_key, json.dumps(weather_data))
    r.expire(cache_key, CACHE_EXPIRY)

    print(f"[CACHE SET] Data '{city}' disimpan ke Redis selama {CACHE_EXPIRY} detik")
    return weather_data


def get_cache_ttl(city):
    """Cek sisa waktu cache (TTL)."""
    cache_key = f"weather:{city.lower()}"
    ttl = r.ttl(cache_key)
    return ttl


def clear_cache(city):
    """Hapus cache untuk kota tertentu."""
    cache_key = f"weather:{city.lower()}"
    r.delete(cache_key)
    print(f"[CACHE CLEARED] Cache untuk '{city}' dihapus")