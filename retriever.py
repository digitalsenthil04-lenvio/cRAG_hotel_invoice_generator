from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

INDEX_PATH = "faiss_index"


def get_retriever():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = FAISS.load_local(
        INDEX_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return db


def retrieve(query, k=5):
    db = get_retriever()
    docs = db.similarity_search(query, k=k)

    context = "\n".join([d.page_content for d in docs])
    return context


if __name__ == "__main__":
    query = "Generate invoice for booking GP123"
    result = retrieve(query)

    print("🔎 Query:")
    print(query)
    print("\n📄 Retrieved Context:\n")
    print(result)
