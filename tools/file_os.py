import os
import shutil
from pathlib import Path
from typing import Optional
from core.config import BASE_DIR
from core.security import konfirmasi_user, _safe_path

def baca_file(nama_file: str) -> str:
    """Membaca isi file."""
    try:
        path = _safe_path(nama_file)
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"Error: File '{nama_file}' tidak ditemukan."
    except PermissionError:
        return f"Error: Akses ditolak untuk membaca '{nama_file}'."
    except Exception as e:
        return f"Gagal membaca file: {str(e)}"

def tulis_file(nama_file: str, isi_teks: str, append: bool = False) -> str:
    """Membuat atau menimpa/menambahkan file dengan teks. JANGAN CETAK isi_teks INI DI CHAT BALASAN!"""
    mode = "a" if append else "w"
    aksi = "Menambahkan (Append) ke File" if append else "Menulis/Menimpa File"
    
    if not konfirmasi_user(aksi, f"File: {nama_file}\nPreview Isi:\n{isi_teks[:100]}..."):
        return "Dibatalkan oleh Bos."
        
    try:
        path = _safe_path(nama_file)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, mode, encoding="utf-8") as f:
            f.write(isi_teks)
        return f"File '{nama_file}' berhasil ditulis."
    except PermissionError:
        return f"Error: Akses ditolak untuk menulis ke '{nama_file}'."
    except Exception as e:
        return f"Gagal menulis file: {str(e)}"

def list_direktori(path_folder: str = ".") -> str:
    """Melihat isi direktori/folder."""
    try:
        path = _safe_path(path_folder)
        items = os.listdir(path)
        return f"Isi folder {path}:\n" + "\n".join(items) if items else "Folder kosong."
    except FileNotFoundError:
        return f"Error: Folder '{path_folder}' tidak ditemukan."
    except PermissionError:
        return f"Error: Akses ditolak untuk melihat isi '{path_folder}'."
    except Exception as e:
        return f"Error saat list direktori: {str(e)}"

def buat_folder(nama_folder: str) -> str:
    """Membuat folder baru."""
    try:
        path = _safe_path(nama_folder)
        os.makedirs(path, exist_ok=True)
        return f"Folder {nama_folder} berhasil dibuat."
    except PermissionError:
        return f"Error: Tidak memiliki izin untuk membuat folder di '{nama_folder}'."
    except Exception as e:
        return f"Gagal membuat folder: {str(e)}"

def hapus_file_atau_folder(path_target: str) -> str:
    """Menghapus file atau folder beserta isinya secara permanen."""
    if not konfirmasi_user("Hapus File/Folder", f"Hapus permanen: {path_target}"):
        return "Dibatalkan oleh Bos."
    try:
        path = _safe_path(path_target)
        if Path(path) == Path(BASE_DIR).resolve():
            return "Error: Direktori root proyek tidak boleh dihapus."
        if os.path.isfile(path):
            os.remove(path)
            return f"File '{path_target}' berhasil dihapus."
        elif os.path.isdir(path):
            shutil.rmtree(path)
            return f"Folder '{path_target}' beserta isinya berhasil dihapus."
        else:
            return f"Error: Target '{path_target}' tidak ditemukan."
    except PermissionError:
        return f"Error: Akses ditolak! Tidak bisa menghapus '{path_target}'."
    except Exception as e:
        return f"Gagal menghapus: {str(e)}"
