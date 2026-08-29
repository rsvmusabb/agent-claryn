import sys
import os
import tempfile
import traceback
import subprocess
from core.security import konfirmasi_user

def eksekusi_kode_python(kode: str, timeout: int = 5) -> str:
    """Menjalankan kode Python di komputer user."""
    if not konfirmasi_user("Eksekusi Skrip Python (RCE)", kode):
        return "Dibatalkan oleh Bos."
        
    try:
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as tf:
            tf.write(kode)
            path = tf.name
        proc = subprocess.run([sys.executable, path], capture_output=True, text=True, timeout=timeout)
        output = proc.stdout if proc.stdout else proc.stderr
        return output if output else "Kode jalan, tidak ada output."
    except subprocess.TimeoutExpired:
        return "Eksekusi dihentikan (Melebihi batas waktu/Timeout)."
    except Exception:
        return traceback.format_exc()
    finally:
        try:
            os.remove(path)
        except Exception:
            pass

def jalankan_perintah_terminal(perintah: str, timeout: int = 15) -> str:
    """Menjalankan perintah terminal/CMD/PowerShell (seperti git, npm, node, python, pip)."""
    if not konfirmasi_user("Jalankan Terminal Command", f"Perintah: {perintah}"):
        return "Dibatalkan oleh Bos."
        
    try:
        proc = subprocess.run(perintah, capture_output=True, text=True, timeout=timeout, shell=True)
        output = proc.stdout if proc.stdout else proc.stderr
        if proc.returncode != 0:
            return f"Error (Exit Code {proc.returncode}):\n{output}"
        return output if output else "Perintah jalan, tidak ada output."
    except subprocess.TimeoutExpired:
        return "Eksekusi dihentikan (Timeout 15 detik)."
    except Exception:
        return traceback.format_exc()
