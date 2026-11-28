
from pathlib import Path
from pypdf import PdfReader

# Step 1: Documents folder ka path
folder = Path("documents")

# Step 2: PDF files find karna
pdf_files = list(folder.glob("*.pdf"))

print("Total PDF files found:", len(pdf_files))

# Step 3: Check PDFs
if not pdf_files:
    print("No PDF files found! Check documents folder.")

else:

    # Step 4: Har PDF ko read karna
    for pdf in pdf_files:

        print("\n" + "=" * 50)

        print("PDF Name:", pdf.name)

        # PDF open karna
        reader = PdfReader(str(pdf))

        # Total pages
        print("Total Pages:", len(reader.pages))

        # Empty text variable
        extracted_text = ""

        # Step 5: Har page se text extract karna
        for page in reader.pages:

            page_text = page.extract_text() or ""

            extracted_text += page_text

        # Step 6: Characters count
        print("Extracted Characters:", len(extracted_text))

        # Step 7: Unicode characters handle karna
        safe_text = extracted_text.encode(
            "utf-8",
            errors="replace"
        ).decode("utf-8")

        # Step 8: First 500 characters show karna
        print("\nFirst 500 Characters:")

        print(safe_text[:500])

# Final message
print("\nPDF Processing Completed!")
