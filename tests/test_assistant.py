import unittest
import os
import sys

# Tambahkan root directory ke sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.security import _safe_path
from core.memory import load_memory, catat_ke_memori, panggil_ingatan
from tools.file_os import hapus_file_atau_folder
from main import ClarynAssistant

class TestClarynCore(unittest.TestCase):
    def test_safe_path_valid(self):
        """Tes memastikan path di dalam direktori proyek diizinkan."""
        path = _safe_path("projects/test.txt")
        self.assertTrue(os.path.isabs(path))

    def test_safe_path_traversal_blocked(self):
        """Tes memastikan path traversal di luar base dir ditolak."""
        with self.assertRaises(ValueError):
            _safe_path("../../Windows/System32/calc.exe")

    def test_sanitizer(self):
        """Tes pembersihan output thinking model dan tag internal."""
        dirty = "<think>Ini rahasia</think>Halo Bos manis~ 🌸"
        clean = ClarynAssistant.bersihkan_muntahan_kode(dirty)
        self.assertEqual(clean, "Halo Bos manis~ 🌸")

    def test_memory_system(self):
        """Tes modul memori jangka panjang."""
        res_catat = catat_ke_memori("Tes ingatan unit test")
        self.assertIn("berhasil", res_catat.lower())
        
        ingatan = panggil_ingatan()
        self.assertIn("Tes ingatan unit test", ingatan)

class TestHapusRootProyek(unittest.TestCase):
    def test_hapus_root_ditolak(self):
        """Hapus rekursif tidak boleh menghapus direktori root proyek itu sendiri."""
        sentinel = os.path.join(_safe_path("."), "_sentinel_tes_hapus.txt")
        with open(sentinel, "w", encoding="utf-8") as f:
            f.write("jangan terhapus")
        try:
            for target in [".", "./", ""]:
                hasil = hapus_file_atau_folder(target)
                self.assertTrue(hasil.startswith("Error"), hasil)
                self.assertTrue(os.path.isdir(_safe_path(".")))
                self.assertTrue(os.path.isfile(sentinel))
        finally:
            if os.path.isfile(sentinel):
                os.remove(sentinel)

    def test_hapus_file_biasa_masih_jalan(self):
        """File biasa di subfolder tetap bisa dihapus seperti sebelumnya."""
        path = _safe_path("projects/_tes_hapus.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write("file tes")
        hasil = hapus_file_atau_folder("projects/_tes_hapus.txt")
        self.assertIn("berhasil", hasil.lower())
        self.assertFalse(os.path.exists(path))

if __name__ == "__main__":
    unittest.main()
