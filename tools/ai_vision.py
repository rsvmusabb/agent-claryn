from core.config import vision_client, VISION_MODEL

def lihat_gambar(path_gambar: str, pertanyaan: str) -> str:
    """Melihat file gambar dan menjawab pertanyaan tentang gambar tersebut."""
    try:
        from PIL import Image
        img = Image.open(path_gambar)
        response = vision_client.models.generate_content(
            model=VISION_MODEL,
            contents=[img, pertanyaan]
        )
        return response.text
    except Exception as e:
        return f"Gagal melihat gambar: {e}"

def tugaskan_analis_data(topik: str, data_mentah: str) -> str:
    """Melempar data rumit ke Sub-Agent khusus analis untuk diringkas atau dipikirkan (Tanpa akses OS)."""
    try:
        prompt = f"Kamu adalah AI Analis. Analisis topik ini: '{topik}' berdasarkan data berikut:\n{data_mentah}"
        response = vision_client.models.generate_content(
            model=VISION_MODEL,
            contents=prompt
        )
        return f"Laporan Analis:\n{response.text}"
    except Exception as e:
        return str(e)
