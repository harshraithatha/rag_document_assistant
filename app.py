from pathlib import Path

import streamlit as st

from src.rag_pipeline import RAGPipeline


BASE_DIR = Path(__file__).resolve().parent
DOCUMENTS_DIR = BASE_DIR / "data" / "documents"


st.set_page_config(page_title="RAG Document Assistant")
st.title("RAG Document Assistant")
st.write("Ask questions about the local portfolio documents and get grounded answers with citations.")


@st.cache_resource
def load_pipeline() -> RAGPipeline:
    return RAGPipeline.from_directory(DOCUMENTS_DIR)


pipeline = load_pipeline()
question = st.text_input(
    "Ask a question",
    value="What are the main benefits of retrieval-augmented generation?",
)

if st.button("Generate answer"):
    response = pipeline.ask(question, top_k=3)
    st.subheader("Answer")
    st.write(response["answer"])

    st.subheader("Citations")
    for citation in response["citations"]:
        st.markdown(
            f"- **{citation['source']}** | chunk `{citation['chunk_id']}` | score `{citation['score']:.3f}`"
        )
        st.caption(citation["text"])
