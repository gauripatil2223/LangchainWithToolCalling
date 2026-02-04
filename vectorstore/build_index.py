from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

docs = open("data/docs.txt").read().split("\n\n")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.from_texts(docs, embeddings)
vectorstore.save_local("vectorstore/faiss_index")

print("FAISS index built")
