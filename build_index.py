import pickle
import os
import faiss

from app.document_loader import load_documents
from app.chunker import chunk_documents
from app.vector_db import build_faiss_index

print("Loading documents...")
documents = load_documents("data/annual_reports")

print("Chunking...")
chunks = chunk_documents(documents)

print("Building FAISS index...")
index, data = build_faiss_index(chunks)

os.makedirs("vector_store", exist_ok=True)

# ✅ FIXED FILE NAME
faiss.write_index(index, "vector_store/index.faiss")

with open("vector_store/chunks.pkl", "wb") as f:
    pickle.dump(data, f)

print("DONE: Index built and saved!")