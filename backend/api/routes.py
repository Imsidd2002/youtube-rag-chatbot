from fastapi import APIRouter, HTTPException

from models.request import LoadVideoRequest, ChatRequest
from models.response import LoadVideoResponse, ChatResponse

from services.transcript import fetch_transcript
from services.indexing import chunk_text, create_embeddings
from services.vector_store import (
    is_video_indexed,
    save_vector_store,
    load_vector_store
)
from services.rag import generate_rag_ans


router = APIRouter(prefix="/api", tags=["YouTube RAG"])


@router.post("/video/load", response_model=LoadVideoResponse)
def load_video(req: LoadVideoRequest):
    video_id = req.video_id

    # 1.Check if video already indexed
    if is_video_indexed(video_id):
        return LoadVideoResponse(
            status="already_indexed",
            message="Video already indexed",
            video_id=video_id
        )

    # 2.Fetch transcript
    try:
        transcript = fetch_transcript(video_id)
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    # 3.Chunk transcript (Document objects)
    chunks = chunk_text(transcript, video_id)

    if not chunks:
        raise HTTPException(
            status_code=500,
            detail="Failed to generate text chunks"
        )

    # 4️.Create embeddings + FAISS index
    try:
        vector_store = create_embeddings(chunks)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Embedding creation failed: {str(e)}"
        )

    # 5️.Save FAISS index locally
    save_vector_store(video_id, vector_store)

    return LoadVideoResponse(
        status="success",
        message="Video indexed successfully",
        video_id=video_id
    )

@router.post("/chat", response_model=ChatResponse)
def chat_with_video(req: ChatRequest):
    video_id = req.video_id
    question = req.question

    # 1️.Ensure video is indexed
    if not is_video_indexed(video_id):
        raise HTTPException(
            status_code=404,
            detail="Video not indexed. Please load the video first."
        )

    # 2️.Load FAISS vector store
    try:
        vector_store = load_vector_store(video_id)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    # 3️.Generate RAG answer
    answer, sources = generate_rag_ans(
        vector_store=vector_store,
        question=question
    )

    return ChatResponse(
        video_id=video_id,
        answer=answer,
        sources=sources
    )

