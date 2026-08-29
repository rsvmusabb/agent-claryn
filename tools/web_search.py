import requests
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS
import logging

logging.getLogger("duckduckgo_search").setLevel(logging.CRITICAL)

def cari_di_internet(query: str, max_results: int = 5) -> str:
    """Mencari informasi di internet via mesin pencari secara real-time. Gunakan ini jika butuh info/dokumentasi terbaru.
    Args:
        query: Kata kunci pencarian (misal: 'harga saham BBCA terbaru', 'cara install react')
        max_results: Batas jumlah hasil pencarian.
    """
    try:
        results = []
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=max_results):
                title = r.get("title", "")
                href = r.get("href", "")
                body = r.get("body", "")
                results.append(f"Judul: {title}\nLink: {href}\nSnippet: {body}\n")
        
        if not results:
            return "Pencarian tidak menemukan hasil."
        return "\n".join(results)
    except Exception as e:
        return f"Gagal melakukan pencarian: {str(e)}"

def baca_halaman_web(url: str) -> str:
    """Mengekstrak teks mentah dari suatu URL (website). Gunakan ini setelah melakukan pencarian jika butuh detail isi halamannya.
    Args:
        url: Link website yang ingin dibaca.
    """
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Hapus script, style, dan elemen tidak penting
        for element in soup(["script", "style", "nav", "footer", "header", "aside"]):
            element.decompose()
            
        teks = soup.get_text(separator=' ', strip=True)
        # Batasi hingga 5000 karakter agar tidak memberatkan memory chat
        return teks[:5000] + ("..." if len(teks) > 5000 else "")
    except Exception as e:
        return f"Gagal membaca halaman {url}: {str(e)}"
