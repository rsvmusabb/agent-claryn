from tools.file_os import baca_file, tulis_file, list_direktori, buat_folder, hapus_file_atau_folder
from tools.executor import eksekusi_kode_python, jalankan_perintah_terminal
from tools.web_search import cari_di_internet, baca_halaman_web
from tools.vision import analisa_layar
from tools.ai_vision import lihat_gambar, tugaskan_analis_data
from tools.location import cek_lokasi_dan_waktu
from tools.rag_search import cari_di_dokumen_lokal
from core.memory import catat_ke_memori, panggil_ingatan

tools_agent = [
    baca_file, tulis_file, eksekusi_kode_python, jalankan_perintah_terminal,
    list_direktori, buat_folder, hapus_file_atau_folder, 
    catat_ke_memori, panggil_ingatan,
    cari_di_internet, baca_halaman_web,
    lihat_gambar, tugaskan_analis_data, analisa_layar,
    cek_lokasi_dan_waktu, cari_di_dokumen_lokal
]
