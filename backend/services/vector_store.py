import os
from langchain_community.vectorstores import FAISS
from langchain_nomic import NomicEmbeddings

# Base directory where all FAISS indexes will be stored
BASE_DIR = "data/faiss_indexes"

def _get_video_index_path(video_id: str) -> str:
    """
    Returns the filesystem path for a video's FAISS index.
    """
    return os.path.join(BASE_DIR, video_id)

def is_video_indexed(video_id: str) -> bool:
    """
    Check whether a FAISS index already exists for the given video.
    """
    return os.path.exists(_get_video_index_path(video_id))

def save_vector_store(video_id: str, vector_store: FAISS) -> None:
    """
    Persist FAISS vector store to local disk.
    """
    path = _get_video_index_path(video_id)
    os.makedirs(path, exist_ok=True)

    vector_store.save_local(path)

def load_vector_store(video_id: str) -> FAISS:
    """
    Load FAISS vector store for a video from local disk.
    """
    path = _get_video_index_path(video_id)

    if not os.path.exists(path):
        raise FileNotFoundError(
            f"No FAISS index found for video_id: {video_id}"
        )

    embeddings = NomicEmbeddings(model="nomic-embed-text-v1.5")

    return FAISS.load_local(
        path,
        embeddings,
        allow_dangerous_deserialization=True
    )
