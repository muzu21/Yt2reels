from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class Job(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    youtube_url: str
    duration: int
    reel_count: int
    caption_style: str
    language: str
    watermark: Optional[str] = None
    status: str = "queued"
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Clip(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    job_id: int = Field(index=True)
    title: str
    hook: str
    description: str
    hashtags: str
    viral_score: float
    reason: str
    video_path: str
    captions_path: str
    content_pack_path: str
