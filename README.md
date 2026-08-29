# 🌸 Claryn - Personal AI Desktop Assistant

<p align="center">
  <img src="assets/claryn.png" alt="Claryn Persona" width="180" style="border-radius: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.5);">
</p>

<p align="center">
  <strong>Asisten Pribadi Desktop Berbasis AI Generatif Modern, Multi-Modal & Agentic OS Control</strong><br>
  <em>Lembut, Cerdas, Cekatan, dan Berstandar Enterprise</em>
</p>

---

## 🌟 Fitur Utama

- **🎭 Symmetrical Luxury UI (Frameless & Transparent):** 
  Antarmuka berbasis Webview2 modern dengan *cyber-kawaii dark glassmorphism*, streaming token real-time, dan micro-interaction 60 FPS yang super ringan.
- **⚡ Dual-Engine Fallback Protocol (Gemini + Groq):** 
  Ditenagai oleh **Google Gemini 2.5/Flash-Lite** dengan *automatic fallback* ke **Groq (Llama 3.3 70B)** jika terjadi *rate-limit* (429) atau kendala jaringan.
- **👁️ Screen Vision Awareness:** 
  Dapat menganalisa tampilan layar desktop secara real-time untuk membantu *debugging* kode atau mendeteksi konteks kerja pengguna.
- **🌐 Real-Time Web Research:** 
  Alat penelusuran mandiri berbasis DuckDuckGo & BeautifulSoup untuk mencari dokumentasi teknis terbaru tanpa meninggalkan desktop.
- **🧠 Long-Term Memory System:** 
  Memori jangka panjang terstruktur untuk mengingat preferensi, kebiasaan, dan aturan khusus pengguna lintas sesi.
- **🛡️ Sandbox & Path Traversal Protection:** 
  Sistem keamanan berbasis `pathlib` yang mengisolasi eksekusi file dan menjaga integritas sistem operasi pengguna.

---

## 📂 Struktur Proyek

```text
AGENT DULLS/
├── assets/                  # Aset multimedia (avatar, icon, audio)
│   ├── claryn.png
│   └── welcome.mp3
├── core/                    # Engine inti & arsitektur sistem
│   ├── avatar_webview.py    # GUI PyWebView controller & Native Bridge
│   ├── config.py            # Konfigurasi environment & AI Client
│   ├── fallback_engine.py   # Multi-step tool loop untuk Groq Llama 3
│   ├── memory.py            # Manajemen memori permanen JSON
│   ├── prompts.py           # Persona & System Instruction Claryn
│   ├── security.py          # Validasi path traversal & security sandbox
│   └── voice.py             # Audio helper utilities
├── projects/                # Ruang kerja terorganisir untuk hasil kodingan
│   ├── kalkulator_python/
│   ├── kasir_java/
│   └── sistem_keputusan/
├── tests/                   # Automated Unit Tests
│   └── test_assistant.py
├── tools/                   # Kumpulan modul Agentic Tools
│   ├── __init__.py          # Registry tool yang diekspos ke AI
│   ├── ai_vision.py         # Sub-agent analisis gambar & data
│   ├── executor.py          # Eksekusi script Python & Terminal command
│   ├── file_os.py           # Operasi file system (read, write, delete)
│   ├── location.py          # Deteksi lokasi & zona waktu real-time
│   ├── rag_search.py        # Vector database local document search
│   ├── vision.py            # Screen capture & vision analyzer
│   └── web_search.py        # Web search & web scraping tool
├── web/                     # Frontend UI (HTML5, CSS3, JS)
│   ├── assets/              # Video & live background
│   ├── index.html           # Struktur widget kartu simetris
│   ├── script.js            # Streaming handler & DOM interaksi
│   └── style.css            # Glassmorphism & GPU accelerated styling
├── .env.example             # Template konfigurasi API Key
├── .gitignore               # Proteksi secret leak & file build
├── main.py                  # Entry point utama aplikasi
├── requirements.txt         # Daftar dependensi resmi
├── Start Claryn.vbs         # Launcher background portable
└── README.md                # Dokumentasi proyek
```

---

## 🚀 Panduan Instalasi & Penggunaan

### 1. Kloning & Persiapan Lingkungan
Pastikan Anda menggunakan **Python 3.10+**.

```bash
# Salin template environment
cp .env.example .env
```

Buka file `.env` dan masukkan API Key Anda:
```env
GEMINI_API_KEY=AIzaSy...
GROQ_API_KEY=gsk_...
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

## 🔒 Standar Keamanan & Kode

- **Prinsip Least Privilege:** File rahasia (`.env`, token, database lokal) terlindungi di `.gitignore`.
- **Zero Raw Leak:** Output model disanitasi secara otomatis dari tag internal (`<think>`, XML syntax) sebelum sampai ke UI chat.
- **Single Responsibility Principle:** Pemisahan total antara *Core Logic*, *Tools Execution*, dan *Frontend Presentation*.

---
<p align="center">Made with 💖 by <strong>Musa Abdul Jabbar</strong> (<a href="https://github.com/rsvmusabb">@rsvmusabb</a>)</p>
