
import json
import faiss
from sentence_transformers import SentenceTransformer

# Step 1: Load embedding model
print("Loading embedding model...")
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Step 2: Load FAISS database
index = faiss.read_index("vectorstore/index.faiss")

# Step 3: Load metadata
with open(
    "vectorstore/metadata.json",
    "r",
    encoding="utf-8"
) as file:
    metadata = json.load(file)

print("Vector database loaded successfully!")
print("Total vectors:", index.ntotal)

# Step 4: Ask user a question
query = input("\nEnter you question")

# Step 5: Convert question into embedding
query_embedding = model.encode(
    [query],
    convert_to_numpy=True,
    normalize_embeddings=True
)

query_embedding = query_embedding.astype("float32")

# Step 6: Search top 3 relevant chunks
scores, indices = index.search(query_embedding, 3)

# Step 7: Display results
print("\n===== SEARCH RESULTS =====")

for rank, idx in enumerate(indices[0], start=1):

    if idx == -1:
        continue

    result = metadata[idx]

    print("\nResult:", rank)
    print("Similarity Score:", round(float(scores[0][rank - 1]), 4))
    print("Source:", result["source"])
    print("Page:", result["page"])
    print("Text:", result["text"])

print("\nSearch completed!")
