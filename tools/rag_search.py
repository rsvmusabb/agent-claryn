import os
import chromadb
from core.config import BASE_DIR, API_KEY
from google import genai

class GeminiEmbeddingFunction(chromadb.EmbeddingFunction):
    def __init__(self):
        self.client = genai.Client(api_key=API_KEY)
    
    def __call__(self, input: list[str]) -> list[list[float]]:
        response = self.client.models.embed_content(
            model='text-embedding-004',
            contents=input
        )
        return [e.values for e in response.embeddings]

def cari_di_dokumen_lokal(pertanyaan: str) -> str:
    """Mencari jawaban atau informasi dari dokumen lokal perusahaan/pengguna (PDF, TXT, MD).
    Gunakan tool ini JIKA Bos bertanya tentang isi dokumen, panduan, atau file yang spesifik.
    """
    db_path = os.path.join(BASE_DIR, "core", "chroma_db")
    if not os.path.exists(db_path):
        return "Database dokumen lokal belum tersedia. Minta Bos untuk memasukkan dokumen ke knowledge_base/ dan menjalankan ingest_docs.py terlebih dahulu."
    
    try:
        client = chromadb.PersistentClient(path=db_path)
        collection = client.get_collection(
            name="knowledge_base", 
            embedding_function=GeminiEmbeddingFunction()
        )
        
        results = collection.query(
            query_texts=[pertanyaan],
            n_results=3
        )
        
        if not results['documents'] or not results['documents'][0]:
            return "Tidak ditemukan informasi relevan di dalam dokumen lokal."
            
        konteks = "\n\n---\n\n".join(results['documents'][0])
        return f"Ditemukan informasi relevan dari dokumen lokal:\n{konteks}\n\n(Catatan untuk Claryn: Jawab pertanyaan Bos berdasarkan informasi di atas!)"
        
    except Exception as e:
        return f"Error saat membaca database dokumen: {str(e)}"
