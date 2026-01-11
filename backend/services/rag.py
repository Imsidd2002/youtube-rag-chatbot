from typing import List, Tuple
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
# from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

RAG_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are an assistant answering questions strictly based on a YouTube video's transcript.

Rules:
- Use ONLY the context provided below.
- If the answer is not present in the context, say:"I cannot find this information in the video."

Context:
{context}

Question:
{question}

Answer:
"""
)

def generate_rag_ans(
    vector_store : FAISS,
    question: str,
    k: int = 3) -> Tuple[str,List[dict]]:
    
    """
    Perform RAG
    
    Args:
        vector_store (FAISS): Loaded FAISS index
        question (str): User question
        k (int): Number of retrieved chunks
    
    Returns:
        answer (str): Generated answer
        sources (List[dict]): Metadata of retrieved chunks
    """
    
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )
    
    docs: List[Document] = retriever.invoke(question)
    
    if not docs:
        return (
            "I cannot find this info in the video.",
            []
        )
        
    context = "\n\n".join(doc.page_content for doc in docs)
    
    prompt = RAG_PROMPT.format(
        context=context,
        question=question
    )

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.2,
        max_tokens=None,
        timeout=None,
        max_retries=2,
    )
    
    response = llm.invoke(prompt)
    
    
    sources = [
        {
            "video_id": doc.metadata.get("video_id"),
            "chunk_id": doc.metadata.get("chunk_id")
        }
        for doc in docs
    ]
    
    return response.content , sources
