<p align="center">
  <img src="assets/claryn.png" alt="Claryn Persona" width="180" style="border-radius: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.5);">
</p>

# 🌸 Claryn, Personal AI Desktop Assistant

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB" alt="Python">
  <img src="https://img.shields.io/badge/PRs-welcome-brightgreen" alt="PRs welcome">
  <img src="https://img.shields.io/github/last-commit/rsvmusabb/agent-claryn" alt="Last commit">
  <img src="https://img.shields.io/github/repo-size/rsvmusabb/agent-claryn" alt="Repo size">
</p>

<p align="center"><i>Gemini dan Groq · Vision layar · Riset web real time · Memori jangka panjang</i></p>

<p align="center"><img src="https://skillicons.dev/icons?i=python,windows,github,md" alt="Tech"></p>

<p align="center">
  <strong>Asisten Pribadi Desktop Berbasis AI Generatif Modern, Multi Modal dan Agentic OS Control</strong><br>
  <em>Lembut, Cerdas, Cekatan, dan Berstandar Enterprise</em>
</p>

Claryn adalah asisten desktop pribadi berbahasa Indonesia yang tinggal di layar pengguna. Dia memanggil penggunanya Bos atau Mas, menjawab dengan nada manis dan tenang, lalu mengerjakan tugasnya sendiri: menulis kode, mengolah file, mencari di web, sampai menganalisa isi layar. Dibangun dengan Python dan antarmuka Webview2, Claryn dirancang untuk dipakai harian di desktop Windows.

## 🌟 Fitur Utama

- **🎭 Symmetrical Luxury UI (Frameless dan Transparent):**
  Antarmuka berbasis Webview2 modern dengan *cyber kawaii dark glassmorphism*, streaming token real time, dan micro interaction 60 FPS yang super ringan.
- **⚡ Dual Engine Fallback Protocol (Gemini dan Groq):**
  Ditenagai oleh **Google Gemini 2.5/Flash Lite** dengan *automatic fallback* ke **Groq (Llama 3.3 70B)** jika terjadi *rate limit* (429) atau kendala jaringan.
- **👁️ Screen Vision Awareness:**
  Dapat menganalisa tampilan layar desktop secara real time untuk membantu *debugging* kode atau mendeteksi konteks kerja pengguna.
- **🌐 Real Time Web Research:**
  Alat penelusuran mandiri berbasis DuckDuckGo dan BeautifulSoup untuk mencari dokumentasi teknis terbaru tanpa meninggalkan desktop.
- **🧠 Long Term Memory System:**
  Memori jangka panjang terstruktur untuk mengingat preferensi, kebiasaan, dan aturan khusus pengguna lintas sesi.
- **🧰 Agentic Tools:**
  Menulis dan menjalankan kode, mengelola file, mencari dokumen lokal lewat RAG (ChromaDB), mengecek lokasi dan zona waktu, sampai menganalisa gambar, semua lewat perintah chat.
- **🛡️ Sandbox dan Path Traversal Protection:**
  Sistem keamanan berbasis `pathlib` yang mengisolasi eksekusi file dan menjaga integritas sistem operasi pengguna.

---

## 📂 Struktur Proyek

```text
agent-claryn/
├── assets/                  # Aset multimedia (avatar, audio)
│   ├── claryn.png
│   └── welcome.mp3
├── core/                    # Engine inti dan arsitektur sistem
│   ├── avatar_ui.py         # UI avatar dan tampilan
│   ├── avatar_webview.py    # GUI PyWebView controller dan Native Bridge
│   ├── config.py            # Konfigurasi environment dan AI Client
│   ├── fallback_engine.py   # Multi-step tool loop untuk Groq Llama 3
│   ├── ingest_docs.py       # Pemasukan dokumen ke vector database
│   ├── memory.py            # Manajemen memori permanen JSON
│   ├── prompts.py           # Persona dan System Instruction Claryn
│   ├── security.py          # Validasi path traversal dan security sandbox
│   └── voice.py             # Audio helper utilities
├── projects/                # Ruang kerja terorganisir untuk hasil kodingan
│   ├── kalkulator_python/
│   ├── kasir_java/
│   └── sistem_keputusan/
├── tests/                   # Automated Unit Tests
│   └── test_assistant.py
├── tools/                   # Kumpulan modul Agentic Tools
│   ├── __init__.py          # Registry tool yang diekspos ke AI
│   ├── ai_vision.py         # Sub-agent analisis gambar dan data
│   ├── executor.py          # Eksekusi script Python dan Terminal command
│   ├── file_os.py           # Operasi file system (read, write, delete)
│   ├── location.py          # Deteksi lokasi dan zona waktu real time
│   ├── rag_search.py        # Vector database local document search
│   ├── vision.py            # Screen capture dan vision analyzer
│   └── web_search.py        # Web search dan web scraping tool
├── web/                     # Frontend UI (HTML5, CSS3, JS)
│   ├── assets/              # Video dan live background
│   ├── index.html           # Struktur widget kartu simetris
│   ├── script.js            # Streaming handler dan DOM interaksi
│   └── style.css            # Glassmorphism dan GPU accelerated styling
├── .env.example             # Template konfigurasi API Key
├── .gitignore               # Proteksi secret leak dan file build
├── main.py                  # Entry point utama aplikasi
├── memori_otak.json         # Memori jangka panjang Claryn
├── requirements.txt         # Daftar dependensi resmi
├── Start Claryn.vbs         # Launcher background portable
└── README.md                # Dokumentasi proyek
```

---

## 🚀 Panduan Instalasi dan Penggunaan

### 1. Kloning dan Persiapan Lingkungan
Pastikan Anda menggunakan **Python 3.10+**.

```bash
git clone https://github.com/rsvmusabb/agent-claryn.git
cd agent-claryn

# Salin template environment
cp .env.example .env
```

Buka file `.env` dan masukkan API Key Anda:
```env
GEMINI_API_KEY=masukkan_api_key_anda_disini
GROQ_API_KEY=masukkan_api_key_anda_disini
```

### 2. Pasang Dependensi
```bash
pip install -r requirements.txt
```

### 3. Menjalankan Asisten
```bash
# Mode Terminal / Debugging
python main.py

# Atau klik ganda pada: Start Claryn.vbs (untuk mode desktop background)
```

### 4. Menjalankan Unit Test
```bash
python tests/test_assistant.py
```

---

## 🔒 Standar Keamanan dan Kode

- **Prinsip Least Privilege:** File rahasia (`.env`, token, database lokal) terlindungi di `.gitignore`.
- **Perlindungan Root Proyek:** Tool hapus menolak menghapus direktori root proyek itu sendiri, jadi perintah hapus rekursif tidak bisa menghapus seluruh aplikasi.
- **Zero Raw Leak:** Output model disanitasi secara otomatis dari tag internal (`<think>`, XML syntax) sebelum sampai ke UI chat.
- **Single Responsibility Principle:** Pemisahan total antara *Core Logic*, *Tools Execution*, dan *Frontend Presentation*.
- **Workspace Rapi:** Setiap program yang Claryn buat otomatis masuk ke folder proyek sendiri di dalam `projects/`, bukan berserakan di root.

---
<p align="center">Made with 💖 by <strong>Musa Abdul Jabbar</strong> (<a href="https://github.com/rsvmusabb">@rsvmusabb</a>)</p>
