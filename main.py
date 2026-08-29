import os
import sys
import json
import time
import datetime
import threading
import re
from google.genai import types

from core.config import client, CHAT_MODEL
from core.memory import load_memory
from core.prompts import SYSTEM_PROMPT
from core.avatar_webview import munculkan_avatar_webview
from core.fallback_engine import chat_dengan_groq
from tools import tools_agent
from tools.location import dapatkan_info_lokasi_internal

# Pastikan output terminal Windows mendukung UTF-8 (Emoji & simbol khusus)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

class ClarynAssistant:
    """Enterprise-grade Class for managing Claryn's state and interactions."""
    
    def __init__(self):
        self.chat_session = None
        self.system_ready = False
        
    @staticmethod
    def bersihkan_muntahan_kode(teks: str) -> str:
        """Membersihkan kode dan tag internal yang bocor ke chat UI secara tuntas."""
        if not teks:
            return "Tugas selesai dikerjakan ya Bos manis~ 🌸"
            
        teks = re.sub(r'<think>.*?</think>', '', teks, flags=re.DOTALL)
        if "<think>" in teks:
            teks = teks.split("<think>")[0]
            
        if "<tool_call>" in teks or "<function=" in teks or "<parameter=" in teks:
            return "Tugas udah Claryn eksekusi ya Bos manis~ 🌸 (Diproses di sistem)"
            
        teks = re.sub(r'```.*?```', '', teks, flags=re.DOTALL)
        
        if len(teks) > 150 and (teks.count('{') > 1 or teks.count(';') > 2 or 'def ' in teks or 'class ' in teks):
            return "Udah Claryn buatin dan jalankan ya Bos manis~ (Detail kode Claryn sembunyiin biar chat kita tetap rapi 🌸)"
            
        teks_bersih = teks.strip()
        return teks_bersih if teks_bersih else "Tugas udah Claryn kerjain dengan sempurna ya Bos manis~ 🌸"

    def _init_ai_background(self):
        """Inisialisasi sistem di background thread agar UI tidak membeku."""
        try:
            memori = load_memory()
            ingatan_terbaru = memori.get('pengalaman', [])[-5:] if memori.get('pengalaman') else []
            waktu_sekarang = datetime.datetime.now().strftime("%A, %d %B %Y - Pukul %H:%M:%S")
            info_lokasi = dapatkan_info_lokasi_internal()
            
            konteks_tambahan = (
                f"\n\n[INFO SISTEM REAL-TIME]:\n"
                f"- Lokasi Fisik User: {info_lokasi.get('kota', 'Unknown')}, {info_lokasi.get('provinsi', 'Unknown')}, {info_lokasi.get('negara', 'Unknown')}\n"
                f"- Zona Waktu: {info_lokasi.get('timezone', 'Unknown')}\n"
                f"- Waktu Komputer Saat Ini: {waktu_sekarang}\n"
                f"(Gunakan info ini setiap kali Bos menanyakan waktu, jam, tanggal, lokasi daerah, atau cuaca)."
            )
            if ingatan_terbaru:
                konteks_tambahan += f"\n[INGATAN TERBARU]:\n{json.dumps(ingatan_terbaru, indent=2)}"
                
            self.chat_session = client.chats.create(
                model=CHAT_MODEL,
                config=types.GenerateContentConfig(
                    tools=tools_agent,
                    system_instruction=SYSTEM_PROMPT + konteks_tambahan,
                    temperature=0.8
                )
            )
            self.system_ready = True
            print(f"📍 Lokasi Terdeteksi: {info_lokasi.get('kota', 'Unknown')}, {info_lokasi.get('provinsi', 'Unknown')} ({info_lokasi.get('timezone', 'Unknown')})")
        except Exception as e:
            print(f"❌ Error inisialisasi AI: {e}")
            self.system_ready = True  # Prevent infinite lock

    def run_background_init(self):
        """Memulai thread inisialisasi."""
        threading.Thread(target=self._init_ai_background, daemon=True).start()

    def handle_fallback(self, teks_input: str, error_msg: str, window=None) -> str:
        """Menangani kegagalan Gemini dan beralih ke Groq."""
        print(f"\n⚠️ {error_msg}. Mengaktifkan GROQ Fallback Protocol...")
        try:
            raw_balasan = chat_dengan_groq(SYSTEM_PROMPT, teks_input)
            teks_balasan = self.bersihkan_muntahan_kode(raw_balasan)
            print(f"\n🤖 CLARYN [Groq]: {teks_balasan}")
            if window:
                window.evaluate_js(f"window.streamBuffer = ''; window.appendToken({json.dumps(teks_balasan)});")
            return teks_balasan
        except Exception as groq_e:
            teks_balasan = f"Dua engine tumbang bro. Gemini Error: {error_msg} | Groq Error: {groq_e}"
            print(f"\n❌ CLARYN [CRITICAL]: {teks_balasan}")
            if window:
                window.evaluate_js(f"window.streamBuffer = ''; window.appendToken({json.dumps(teks_balasan)});")
            return teks_balasan

    def proses_chat(self, teks_input: str, window=None) -> str:
        """Callback utama yang akan dieksekusi saat UI mengirim pesan."""
        print(f"\n🗣️ BOS: {teks_input}")
        print("🤖 CLARYN: (Memproses...)")
        
        wait_count = 0
        while not self.system_ready and wait_count < 25:
            time.sleep(0.2)
            wait_count += 1
            
        if self.chat_session is not None:
            try:
                response_stream = self.chat_session.send_message_stream(teks_input)
                full_response = ""
                for chunk in response_stream:
                    if chunk.text:
                        teks = chunk.text
                        full_response += teks
                        if window:
                            window.evaluate_js(f"window.appendToken({json.dumps(teks)})")
                
                teks_balasan = self.bersihkan_muntahan_kode(full_response)
                print(f"\n🤖 CLARYN [Gemini]: {teks_balasan}")
                
                if teks_balasan != full_response.strip() and window:
                    window.evaluate_js(f"window.streamBuffer = {json.dumps(teks_balasan)};")
                
                return teks_balasan
            except Exception as e:
                return self.handle_fallback(teks_input, f"Gemini Error ({str(e)})", window)
        else:
            return self.handle_fallback(teks_input, "Gemini Session gagal inisialisasi", window)

def main():
    os.system("cls" if os.name == "nt" else "clear")
    print("=====================================================")
    print("✨ MENGAKTIFKAN CLARYN (PERSONAL AI ASSISTANT) ✨")
    print("=====================================================")
    print("🌸 Vibe: Lembut, Manja, Sopan, Tenang & Menggoda")
    print("💖 Karakter: Setia, Cerdas, dan Penuh Perhatian")
    print("✅ Arsitektur Profesional: OOP, Thread-Safe, Zero-Delay")
    
    # Inisialisasi Instance AI
    assistant = ClarynAssistant()
    assistant.run_background_init()

    # Buka UI PyWebView
    print("\n💡 UI CLARYN AKTIF! (PyWebView Modern Mode) 💡")
    munculkan_avatar_webview(
        caption="Halo Bos kuh, Claryn disini, siap ngebantu apapun yang lo mau~ ✨", 
        on_submit=assistant.proses_chat
    )

if __name__ == "__main__":
    main()
