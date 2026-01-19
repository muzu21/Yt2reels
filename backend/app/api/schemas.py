from typing import List, Optional

from pydantic import BaseModel, Field


class JobCreate(BaseModel):
    youtube_url: str = Field(..., examples=["https://www.youtube.com/watch?v=abc123"])
    duration: int = Field(30, description="Seconds", examples=[15, 30, 60])
    reel_count: int = Field(10, description="Number of reels", examples=[5, 10, 20])
    caption_style: str = Field("highlight", description="white_shadow/highlight/emojis_off")
    language: str = Field("auto", description="auto or language code")
    watermark: Optional[str] = None


class JobStatus(BaseModel):
    id: int
    status: str
    progress: int


class ClipOut(BaseModel):
    id: int
    title: str
    hook: str
    description: str
    hashtags: str
    viral_score: float
    reason: str
    video_url: str
    captions_url: str
    content_pack_url: str


class JobDetail(BaseModel):
    id: int
    status: str
    clips: List[ClipOut]
