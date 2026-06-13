import streamlit as st
import faiss
import pickle

from app.embeddings import get_embedding_model
from app.rag_pipeline import generate_answer
from app.report_generator import generate_report

from guardrails.input_guardrail import validate_input
from guardrails.output_guardrail import validate_output

st.set_page_config(
    page_title="Enterprise RAG Chat",
    layout="wide"
)

st.title("📊 Enterprise RAG Chat System")


@st.cache_resource
def load_data():

    index = faiss.read_index("vector_store/index.faiss")

    with open("vector_store/chunks.pkl", "rb") as f:
        data = pickle.load(f)

    chunks = data["chunks"]

    model = get_embedding_model()

    return index, chunks, model


index, chunks, model = load_data()

query = st.text_input("Ask your question:")

if st.button("Search") and query:

    valid, result = validate_input(query)

    if not valid:

        st.error(result)

    else:

        # Generate query embedding
        query_embedding = model.encode(
            [query]
        ).astype("float32")

        # FAISS Search
        D, I = index.search(
            query_embedding,
            k=50
        )

        retrieved_results = []

        for idx in I[0]:

            if 0 <= idx < len(chunks):

                retrieved_results.append(
                    chunks[idx]
                )

        # Use top retrieved chunks
        selected_results = retrieved_results[:10]

        contexts = [
            item["content"]
            for item in selected_results
        ]

        # Generate answer
        answer = generate_answer(
            query,
            contexts
        )

        # Output guardrail
        answer = validate_output(answer)

        # Display answer
        st.subheader("Answer")
        st.write(answer)

        # Generate PDF report
        try:

            pdf_file = generate_report(
                query=query,
                answer=answer
            )

            with open(pdf_file, "rb") as f:

                st.download_button(
                    label="📄 Download Report",
                    data=f,
                    file_name="report.pdf",
                    mime="application/pdf"
                )

        except Exception as e:

            st.warning(
                f"Report generation failed: {e}"
            )

        # Sources
        st.subheader("Sources")

        for item in selected_results:

            st.write(item["metadata"])