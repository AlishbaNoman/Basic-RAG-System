
from pathlib import Path
import json
import numpy as npe
import faiss
from sentence_transformers import SentenceTransformer

# Step 1: Load chunks
with open("chunks.json", "r", encoding="utf-8") as file:
    all_chunks = json.load(file)

print("Total chunks loaded:", len(all_chunks))

# Step 2: Prepare text
texts = [
    chunk["text"].encode("utf-8", errors="replace").decode("utf-8")
    for chunk in all_chunks
]

# Step 3: Load embedding model
model_name = "sentence-transformers/all-MiniLM-L6-v2"

print("\nLoading embedding model...")
model = SentenceTransformer(model_name)

# Step 4: Convert text into embeddings
print("\nCreating embeddings...")

embeddings = model.encode(
    texts,
    convert_to_numpy=True,
    show_progress_bar=True,
    normalize_embeddings=True
)

embeddings = embeddings.astype("float32")

print("Embedding shape:", embeddings.shape)

# Step 5: Create FAISS index
dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)
index.add(embeddings)

# Step 6: Save FAISS index
vectorstore_folder = Path("vectorstore")
vectorstore_folder.mkdir(exist_ok=True)

faiss.write_index(
    index,
    str(vectorstore_folder / "index.faiss")
)

# Step 7: Save chunk metadata
with open(
    vectorstore_folder / "metadata.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(all_chunks, file, ensure_ascii=True, indent=4)

print("\nTotal vectors stored:", index.ntotal)
print("Vector database created successfully!")
