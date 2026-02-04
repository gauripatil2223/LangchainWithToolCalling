from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.tools import tool

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(
    "vectorstore/faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

@tool
def document_retrieval(query: str) -> str:
    """
    Retrieve relevant policy or documentation text from the knowledge base.
    Use this tool only when factual or policy-backed information is required.
    """
    docs = vectorstore.similarity_search(query, k=3)
    if not docs:
        return "NO_RELEVANT_DOCUMENTS"

    return "\n".join(
        f"{d.page_content} (source: policy_docs)"
        for d in docs
    )
