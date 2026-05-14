import os
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import CharacterTextSplitter

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def load_legal_knowledge():
    file_path = "legal_data/legal_reference.txt"
    
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found. Creating a placeholder.")
        os.makedirs("legal_data", exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("Sample legal reference text regarding Indian law and documentation.")

    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    
   
    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    docs = text_splitter.split_text(text)
    
    
    if not docs:
        print("Warning: legal_reference.txt is empty. Using a default document.")
        docs = ["Default legal reference text."]

    return FAISS.from_texts(docs, embeddings)


vector_db = load_legal_knowledge()

def retrieve_reference(query):
    results = vector_db.similarity_search(query, k=2)
    return [r.page_content for r in results]