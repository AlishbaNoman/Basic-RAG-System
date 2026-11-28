
from pathlib import Path
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import json

# Step 1: Documents folder
folder = Path("documents")

# Step 2: Find PDF files
pdf_files = list(folder.glob("*.pdf"))

print("Total PDFs found:", len(pdf_files))

# Step 3: Create text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

all_chunks = []

# Step 4: Read each PDF
for pdf in pdf_files:

    print("\nProcessing:", pdf.name)

    reader = PdfReader(str(pdf))

    # Step 5: Read each page
    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text() or ""

        # Step 6: Split text into chunks
        chunks = text_splitter.split_text(page_text)

        # Step 7: Store chunks with metadata
        for chunk_number, chunk in enumerate(chunks, start=1):

            all_chunks.append({
                "text": chunk,
                "source": pdf.name,
                "page": page_number,
                "chunk": chunk_number
            })

# Step 8: Display results
print("\nTotal chunks created:", len(all_chunks))

for i, chunk in enumerate(all_chunks[:3], start=1):

    print("\n" + "=" * 50)
    print("Chunk:", i)
    print("Source:", chunk["source"])
    print("Page:", chunk["page"])
    print("Text:")
    print(chunk["text"])

# Step 9: Save chunks
output_file = Path("chunks.json")

with open(output_file, "w", encoding="utf-8") as file:
    json.dump(all_chunks, file, ensure_ascii=True, indent=4)

print("\nAll chunks saved successfully!")
