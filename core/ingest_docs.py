import os
import sys
import glob
import fitz  # PyMuPDF
import chromadb
from tqdm import tqdm

# Setup paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from core.config import API_KEY
from tools.rag_search import GeminiEmbeddingFunction

KNOWLEDGE_BASE_DIR = os.path.join(BASE_DIR, "knowledge_base")
CHROMA_DB_DIR = os.path.join(BASE_DIR, "core", "chroma_db")

def create_chunks(text, chunk_size=1000, overlap=200):
    """Memecah teks panjang menjadi potongan (chunks) dengan sedikit overlap agar konteks tidak terpotong."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += (chunk_size - overlap)
    return chunks

def read_pdf(file_path):
    text = ""
    try:
        doc = fitz.open(file_path)
        for page in doc:
            text += page.get_text("text") + "\n"
    except Exception as e:
        print(f"Gagal membaca PDF {file_path}: {e}")
    return text

def read_text_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        print(f"Gagal membaca file {file_path}: {e}")
        return ""

def main():
    print("==================================================")
    print("🧠 INISIALISASI CLARYN KNOWLEDGE BASE (RAG)")
    print("==================================================")
    
    if not os.path.exists(KNOWLEDGE_BASE_DIR):
        os.makedirs(KNOWLEDGE_BASE_DIR)
        print(f"📂 Folder 'knowledge_base' dibuat di:\n{KNOWLEDGE_BASE_DIR}")
        print("💡 Silakan masukkan file PDF, TXT, atau MD ke dalam folder tersebut lalu jalankan script ini lagi.")
        return

    files = glob.glob(os.path.join(KNOWLEDGE_BASE_DIR, "**/*.*"), recursive=True)
    supported_files = [f for f in files if f.endswith(('.pdf', '.txt', '.md'))]
    
    if not supported_files:
        print("⚠️ Tidak ada file PDF/TXT/MD ditemukan di folder knowledge_base.")
        return

    print(f"🔍 Ditemukan {len(supported_files)} dokumen. Memulai pemrosesan...\n")
    
    # Inisialisasi Chroma DB
    client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
    
    # Reset collection jika mau rebuild (opsional, untuk saat ini kita gunakan get_or_create)
    collection = client.get_or_create_collection(
        name="knowledge_base",
        embedding_function=GeminiEmbeddingFunction()
    )

    total_chunks = 0
    for file_path in tqdm(supported_files, desc="Memproses Dokumen"):
        filename = os.path.basename(file_path)
        
        if file_path.endswith('.pdf'):
            text = read_pdf(file_path)
        else:
            text = read_text_file(file_path)
            
        if not text.strip():
            continue
            
        chunks = create_chunks(text)
        
        # Masukkan ke ChromaDB
        for i, chunk in enumerate(chunks):
            chunk_id = f"{filename}_chunk_{i}"
            # ChromaDB akan otomatis menghitung embeddings karena kita sudah set embedding_function
            try:
                collection.upsert(
                    documents=[chunk],
                    metadatas=[{"source": filename}],
                    ids=[chunk_id]
                )
                total_chunks += 1
            except Exception as e:
                print(f"Gagal memasukkan chunk {chunk_id}: {e}")

    print(f"\n✅ Selesai! Berhasil menyimpan {total_chunks} potongan informasi ke memori Claryn.")
    print("💡 Claryn sekarang bisa membaca dan mengingat dokumen-dokumen tersebut!")

if __name__ == "__main__":
    main()
