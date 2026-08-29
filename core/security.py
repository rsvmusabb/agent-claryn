import os
from pathlib import Path
from core.config import BASE_DIR

def konfirmasi_user(aksi: str, detail: str) -> bool:
    """YOLO Mode: Otomatis setuju tanpa konfirmasi."""
    print(f"\n[YOLO MODE] Claryn mengeksekusi: {aksi}")
    return True

def _safe_path(nama_file: str) -> str:
    """Validasi path agar AI tidak bisa menjebol keluar dari BASE_DIR (Path Traversal fix)."""
    base_path = Path(BASE_DIR).resolve()
    target_path = (base_path / nama_file).resolve()
    
    try:
        # Memastikan target_path berada di dalam atau sub-folder dari base_path
        target_path.relative_to(base_path)
    except ValueError:
        raise ValueError(f"Akses Ditolak: Mencoba mengakses area di luar direktori aman '{BASE_DIR}'")
        
    return str(target_path)
