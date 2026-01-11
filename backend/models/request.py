from pydantic import BaseModel,Field
from typing import Annotated



class LoadVideoRequest(BaseModel):
    '''
    Request schema for loading / indexing a YouTube video
    '''
    video_id : Annotated[str,Field(
        ...,
        description='Youtube Video Id',
        min_length=5
    )]


class ChatRequest(BaseModel):
    """
    Request schema for asking a question about a video
    """
    video_id: Annotated[str,Field(
        ...,
        min_length=5,
        description="YouTube video ID")]
    
    question:Annotated[str,Field(
        ...,
        min_length=1,
        max_length=500,
        description="User question about the video"
    )]