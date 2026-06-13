from pathlib import Path
from pypdf import PdfReader


def load_documents(pdf_folder):
    documents = []

    pdf_files = Path(pdf_folder).glob("*.pdf")

    for pdf_file in pdf_files:
        print(f"Processing: {pdf_file.name}")

        try:
            reader = PdfReader(pdf_file)

            for page_num, page in enumerate(reader.pages, start=1):
                try:
                    text = page.extract_text()
                except Exception:
                    text = ""

                if text and text.strip():
                    documents.append(
                        {
                            "content": f"Document: {pdf_file.name}\n\n{text}",
                            "metadata": {
                                "document": pdf_file.name,
                                "page": page_num
                            }
                        }
                    )

        except Exception as e:
            print(f"Error processing {pdf_file.name}: {e}")

    return documents