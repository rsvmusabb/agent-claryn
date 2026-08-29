import os
import webview

# Simpan referensi window di level modul agar pywebview TIDAK merefleksikan objek native WinForms
_app_window = None

# [BUG FIX] Mengizinkan WebView2 memutar audio/video secara otomatis tanpa klik (Autoplay Policy)
os.environ["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = "--autoplay-policy=no-user-gesture-required"

class ClarynWebAPI:
    def __init__(self, on_submit_callback):
        self.on_submit_callback = on_submit_callback

    def minimize_window(self):
        """Minimize window dari UI button."""
        global _app_window
        if _app_window:
            try:
                _app_window.minimize()
            except Exception:
                pass
        return True

    def close_window(self):
        """Menutup window dan aplikasi."""
        global _app_window
        if _app_window:
            try:
                _app_window.destroy()
            except Exception:
                pass
        return True

    def send_message(self, text):
        """Menerima pesan dari UI JS, memproses di Backend, dan mengembalikan teks."""
        if not self.on_submit_callback:
            return {"text": "Fungsi callback belum terhubung.", "duration_ms": 3000}
        
        try:
            global _app_window
            balasan = self.on_submit_callback(text, _app_window)
            duration_ms = int(2000 + (len(balasan) * 50))
            return {"text": balasan, "duration_ms": duration_ms}
        except Exception as e:
            import traceback
            traceback.print_exc()
            return {"text": f"Error: {str(e)}", "duration_ms": 5000}


def munculkan_avatar_webview(caption: str, on_submit, blocking: bool = True):
    """
    Meluncurkan Webview2 Ultra-Ringan, Cepat, dan 100% Bebas Freeze & Bebas COM Exception.
    """
    global _app_window
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    html_path = os.path.join(base_dir, "web", "index.html")

    api = ClarynWebAPI(on_submit)

    # Buat window Portrait Symmetrical Card
    _app_window = webview.create_window(
        'Claryn UI', 
        url=html_path, 
        js_api=api,
        width=380, 
        height=620,
        background_color='#0c0614',
        frameless=True,
        transparent=True,
        easy_drag=False,
        on_top=True
    )

    if blocking:
        webview.start(gui='edgechromium' if os.name == 'nt' else 'cef', debug=False)
    else:
        webview.start(gui='edgechromium', debug=False)
