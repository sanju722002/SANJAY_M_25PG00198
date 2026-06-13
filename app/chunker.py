from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = []

    for doc in documents:
        text_chunks = splitter.split_text(doc["content"])

        for chunk in text_chunks:
            chunks.append(
                {
                    "content": chunk,
                    "metadata": doc["metadata"]
                }
            )

    return chunks