
from pydantic import BaseModel
from typing import Optional,List



class Source(BaseModel):
    video_id:str
    chunk_id :int
    
class LoadVideoResponse(BaseModel):
    """
    Response after video is processed / already indexed
    """
    status: str
    message: str
    video_id: str


class ChatResponse(BaseModel):
    """
    Chat response generated using RAG
    """
    answer: str
    video_id: str
    sources: Optional[List[Source]] = None
