from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_openai import OpenAIEmbeddings, ChatOpenAI
# from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from langchain_nomic import NomicEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from typing import List
from langchain_core.documents import Document


def chunk_text(text: str,video_id: str) -> List[Document]:
    """Splits transcipt text into overlapping chunks

    Args:
        text (str)
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 1000,
        chunk_overlap = 200
    )
    chunks = splitter.create_documents([text])
    
    for i, doc in enumerate(chunks):
        doc.metadata = {
            "video_id": video_id,
            "chunk_id": i
        }

    
    return chunks 

def create_embeddings(chunks : List[str]) -> FAISS:
    """
    Converts text chunks into vector embeddings and returns FAISS index.
    """
    if not chunks:
        raise ValueError("No chunks provided for embeddings")
    
    embeddings = NomicEmbeddings(model="nomic-embed-text-v1.5")
    vector_store = FAISS.from_documents(chunks,embeddings)

    return vector_store