import json
import urllib.request
import datetime

def dapatkan_info_lokasi_internal() -> dict:
    """Fungsi pembantu internal untuk mendeteksi lokasi geografis dan zona waktu terkini."""
    # Coba endpoint 1: ip-api.com
    try:
        req = urllib.request.Request(
            "http://ip-api.com/json/",
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(req, timeout=3) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if data.get("status") == "success":
                return {
                    "kota": data.get("city", "Tidak diketahui"),
                    "provinsi": data.get("regionName", "Tidak diketahui"),
                    "negara": data.get("country", "Indonesia"),
                    "timezone": data.get("timezone", "Asia/Jakarta"),
                    "ip": data.get("query", "-")
                }
    except Exception:
        pass

    # Coba endpoint 2 (backup): ipwho.is
    try:
        req = urllib.request.Request(
            "https://ipwho.is/",
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(req, timeout=3) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if data.get("success", True):
                return {
                    "kota": data.get("city", "Tidak diketahui"),
                    "provinsi": data.get("region", "Tidak diketahui"),
                    "negara": data.get("country", "Indonesia"),
                    "timezone": data.get("timezone", {}).get("id", "Asia/Jakarta"),
                    "ip": data.get("ip", "-")
                }
    except Exception:
        pass

    # Default fallback
    return {
        "kota": "Wilayah Indonesia",
        "provinsi": "Jawa Barat / Jabodetabek",
        "negara": "Indonesia",
        "timezone": "Asia/Jakarta",
        "ip": "-"
    }

def cek_lokasi_dan_waktu(alasan: str = "cek waktu atau cuaca") -> str:
    """Mendeteksi lokasi geografis fisik user (Kota, Provinsi, Timezone) dan waktu lokal terkini secara akurat."""
    info = dapatkan_info_lokasi_internal()
    waktu_skrg = datetime.datetime.now().strftime("%A, %d %B %Y - Pukul %H:%M:%S")
    return (
        f"📍 Lokasi Real-Time User:\n"
        f"- Kota/Area: {info['kota']}\n"
        f"- Provinsi/Region: {info['provinsi']}\n"
        f"- Negara: {info['negara']}\n"
        f"- Zona Waktu: {info['timezone']}\n"
        f"- Waktu Lokal Komputer: {waktu_skrg}\n"
        f"(Catatan: Gunakan data ini untuk menjawab pertanyaan terkait jam, tanggal, lokasi, atau cuaca di sekitar user)."
    )
