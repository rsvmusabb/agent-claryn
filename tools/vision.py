import os
import time
from PIL import ImageGrab
import pyautogui
from core.config import client, CHAT_MODEL

def analisa_layar(instruksi_atau_pertanyaan: str = "Apa yang sedang dibuka di layar saat ini?") -> str:
    """Mengambil screenshot layar PC secara real-time dan menganalisanya dengan AI Vision.
    Gunakan ini JIKA Bos meminta "liat layar", "cek error di VS Code", "lagi ngerjain apa", atau "apa yang ada di layar saya".
    Args:
        instruksi_atau_pertanyaan: Perintah/pertanyaan terkait isi layar (misal: "File apa yang lagi saya buka dan apa kodenya?")
    """
    screenshot = None
    try:
        screenshot = ImageGrab.grab(all_screens=True)
    except Exception:
        try:
            screenshot = ImageGrab.grab()
        except Exception:
            try:
                screenshot = pyautogui.screenshot()
            except Exception:
                pass

    if screenshot is None:
        return "Gagal mengambil screenshot layar (Sesi desktop tidak terdeteksi)."

    try:
        response = client.models.generate_content(
            model=CHAT_MODEL,
            contents=[screenshot, instruksi_atau_pertanyaan]
        )
        return response.text
    except Exception as e:
        return f"Gagal menganalisa tampilan layar: {str(e)}"
