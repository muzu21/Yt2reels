from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.api.schemas import ClipOut, JobCreate, JobDetail, JobStatus
from app.core.db import get_session
from app.models.db import Clip, Job
from app.workers.tasks import enqueue_job

router = APIRouter()


@router.post("/jobs", response_model=JobStatus)
def create_job(payload: JobCreate, session: Session = Depends(get_session)) -> JobStatus:
    job = Job(**payload.model_dump())
    session.add(job)
    session.commit()
    session.refresh(job)
    enqueue_job.delay(job.id)
    return JobStatus(id=job.id, status=job.status, progress=0)


@router.get("/jobs/{job_id}", response_model=JobStatus)
def get_job(job_id: int, session: Session = Depends(get_session)) -> JobStatus:
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return JobStatus(id=job.id, status=job.status, progress=100 if job.status == "completed" else 30)


@router.get("/jobs/{job_id}/clips", response_model=List[ClipOut])
def list_clips(job_id: int, session: Session = Depends(get_session)) -> List[ClipOut]:
    clips = session.exec(select(Clip).where(Clip.job_id == job_id)).all()
    return [
        ClipOut(
            id=clip.id,
            title=clip.title,
            hook=clip.hook,
            description=clip.description,
            hashtags=clip.hashtags,
            viral_score=clip.viral_score,
            reason=clip.reason,
            video_url=f"/clips/{clip.id}/download",
            captions_url=f"/clips/{clip.id}/captions",
            content_pack_url=f"/clips/{clip.id}/content-pack",
        )
        for clip in clips
    ]


@router.get("/clips/{clip_id}/download")
def download_clip(clip_id: int, session: Session = Depends(get_session)) -> dict:
    clip = session.get(Clip, clip_id)
    if not clip:
        raise HTTPException(status_code=404, detail="Clip not found")
    return {"path": clip.video_path}


@router.get("/clips/{clip_id}/captions")
def download_captions(clip_id: int, session: Session = Depends(get_session)) -> dict:
    clip = session.get(Clip, clip_id)
    if not clip:
        raise HTTPException(status_code=404, detail="Clip not found")
    return {"path": clip.captions_path}


@router.get("/clips/{clip_id}/content-pack")
def download_content_pack(clip_id: int, session: Session = Depends(get_session)) -> dict:
    clip = session.get(Clip, clip_id)
    if not clip:
        raise HTTPException(status_code=404, detail="Clip not found")
    return {"path": clip.content_pack_path}


@router.get("/jobs/{job_id}/detail", response_model=JobDetail)
def job_detail(job_id: int, session: Session = Depends(get_session)) -> JobDetail:
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    clips = list_clips(job_id, session)
    return JobDetail(id=job.id, status=job.status, clips=clips)
