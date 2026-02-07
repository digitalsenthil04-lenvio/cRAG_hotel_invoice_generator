import glob
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

DATA_PATH = "data/*.txt"
INDEX_PATH = "faiss_index"


def load_documents():
    documents = []
    for file in glob.glob(DATA_PATH):
        loader = TextLoader(file)
        documents.extend(loader.load())
    return documents


def build_index():
    print("Loading documents...")
    docs = load_documents()

    print(f"Loaded {len(docs)} documents")

    print("Creating embeddings...")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("Building FAISS index...")
    db = FAISS.from_documents(docs, embeddings)

    print("Saving index...")
    db.save_local(INDEX_PATH)

    print("✅ Index built successfully!")


if __name__ == "__main__":
    build_index()
