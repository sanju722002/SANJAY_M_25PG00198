import pickle


def load_chunks():
    with open("vector_store/chunks.pkl", "rb") as f:
        data = pickle.load(f)

    return data["chunks"]


def get_document_names():
    chunks = load_chunks()

    docs = set()

    for chunk in chunks:
        docs.add(chunk["metadata"]["document"])

    return list(docs)


def delete_document(doc_name):
    chunks = load_chunks()

    updated_chunks = [
        chunk
        for chunk in chunks
        if chunk["metadata"]["document"] != doc_name
    ]

    with open("vector_store/chunks.pkl", "wb") as f:
        pickle.dump({"chunks": updated_chunks}, f)

    return len(chunks) - len(updated_chunks)

def update_document(old_doc, new_doc):
    chunks = load_chunks()

    for chunk in chunks:
        if chunk["metadata"]["document"] == old_doc:
            chunk["metadata"]["document"] = new_doc

    with open("vector_store/chunks.pkl", "wb") as f:
        pickle.dump({"chunks": chunks}, f)

    return True
def add_document(chunk):

    chunks = load_chunks()

    chunks.append(chunk)

    with open("vector_store/chunks.pkl", "wb") as f:
        pickle.dump({"chunks": chunks}, f)

    return True