import unittest
import os
import sys

# Tambahkan root directory ke sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.security import _safe_path
from core.memory import load_memory, catat_ke_memori, panggil_ingatan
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

if __name__ == "__main__":
    unittest.main()
