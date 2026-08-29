import os
import json
import threading
from core.config import BASE_DIR
from typing import Dict, Any

MEMORY_FILE = os.path.join(BASE_DIR, "memori_otak.json")
_memory_lock = threading.Lock()

def load_memory() -> Dict[str, Any]:
    """Membaca data memori dari file JSON secara aman (thread-safe)."""
    with _memory_lock:
        if os.path.exists(MEMORY_FILE):
            try:
                with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                pass
        return {"pengalaman": [], "catatan_penting": ""}

def save_memory(data: Dict[str, Any]) -> None:
    """Menyimpan data memori ke file JSON secara aman (thread-safe)."""
    with _memory_lock:
        try:
            with open(MEMORY_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
        except IOError as e:
            print(f"Error saving memory: {e}")

def catat_ke_memori(catatan_baru: str) -> str:
    """Menyimpan informasi penting, preferensi user, atau aturan ke memori jangka panjang.
    Gunakan ini JIKA Bos meminta "ingat ya", "mulai sekarang", atau agar kamu tidak kerja 2x.
    
    Args:
        catatan_baru: Informasi yang harus diingat permanen (misal: "Bos suka kopi")
    """
    memori = load_memory()
    memori["pengalaman"].append(catatan_baru)
    save_memory(memori)
    return "Data berhasil disimpan di memori permanen Claryn."

def panggil_ingatan() -> str:
    """Membaca SEMUA ingatan/memori jangka panjang yang pernah dicatat.
    Gunakan ini JIKA kamu merasa melupakan preferensi Bos, atau Bos bertanya "ingat nggak apa yang gue bilang".
    """
    memori = load_memory()
    if not memori["pengalaman"]:
        return "Memori masih kosong, belum ada catatan."
    return "Ingatan Claryn saat ini:\n" + "\n".join([f"- {m}" for m in memori["pengalaman"]])
