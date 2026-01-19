from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "ReelViral AI"
    database_url: str = "sqlite:///./reelviral.db"
    redis_url: str = "redis://redis:6379/0"
    media_root: str = "./media"
    max_video_minutes: int = 60


settings = Settings()
