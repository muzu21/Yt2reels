from celery import Celery
from sqlmodel import Session

from app.core.config import settings
from app.core.db import engine
from app.models.db import Clip, Job
from app.services.pipeline import run_pipeline

celery_app = Celery("reelviral", broker=settings.redis_url, backend=settings.redis_url)


@celery_app.task(name="reelviral.process_job")
def enqueue_job(job_id: int) -> None:
    with Session(engine) as session:
        job = session.get(Job, job_id)
        if not job:
            return
        job.status = "processing"
        session.add(job)
        session.commit()

        transcript_segments = [
            "Listen, this is the biggest mistake creators make.",
            "Here is the secret to making your hooks pop.",
            "Do this now if you want to grow fast.",
            "The craziest result came after we changed one line.",
        ]
        clips = run_pipeline(transcript_segments, reel_count=job.reel_count)

        for clip_asset in clips:
            clip = Clip(
                job_id=job.id,
                title=clip_asset.title,
                hook=clip_asset.hook,
                description=clip_asset.description,
                hashtags=clip_asset.hashtags,
                viral_score=clip_asset.score,
                reason=clip_asset.reason,
                video_path=clip_asset.video_path,
                captions_path=clip_asset.captions_path,
                content_pack_path=clip_asset.content_pack_path,
            )
            session.add(clip)
        job.status = "completed"
        session.add(job)
        session.commit()
