# ReelViral AI

ReelViral AI converts long YouTube videos into AI estimated viral Instagram Reels. Paste a YouTube
link, pick your reel settings, and generate 5–20 clips with captions, hooks, and content packs.

> **Disclaimer**: ReelViral AI does **not** access YouTube “Most replayed” analytics. All clip picks
> are labeled as **AI Estimated Viral Moments**.

## Tech Stack

- **Backend**: FastAPI, Celery, Redis, SQLite (SQLModel)
- **AI/Video Tools**: yt-dlp, faster-whisper, FFmpeg (commands provided in pipeline)
- **Frontend**: Next.js, Tailwind CSS

## Folder Structure

```
backend/
  app/
    api/             # FastAPI routes + schemas
    core/            # Settings + database
    models/          # SQLModel entities
    services/        # Viral scoring + pipeline
    workers/         # Celery tasks
frontend/
  components/        # UI components
  pages/             # Next.js pages
  styles/            # Tailwind globals
infra/
  docker-compose.yml
```

## API Endpoints

- `POST /jobs`
- `GET /jobs/{id}`
- `GET /jobs/{id}/clips`
- `GET /clips/{clip_id}/download`
- `GET /clips/{clip_id}/captions`
- `GET /clips/{clip_id}/content-pack`

## Viral Moments Detector (MVP)

1. Download YouTube video via `yt-dlp`.
2. Extract audio + transcribe with `faster-whisper`.
3. Split transcript into segments and score each with:

```
ViralScore = HookScore + EmotionScore + EnergyScore + ValueScore + CuriosityScore
```

4. Pick top-ranked segments, remove overlaps, and ensure strong hooks.
5. Render vertical 9:16 clips with FFmpeg.

## FFmpeg Commands (examples)

- Clip extraction + vertical crop:

```
ffmpeg -y -i input.mp4 -ss 10 -to 40 \
  -vf "scale=1080:1920:force_original_aspect_ratio=cover,crop=1080:1920" \
  -c:v libx264 -c:a aac clip_1.mp4
```

- Burn captions:

```
ffmpeg -y -i clip_1.mp4 \
  -vf "subtitles=clip_1.srt:force_style='Fontsize=28,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=3'" \
  clip_1_captioned.mp4
```

- Vertical crop fallback:

```
ffmpeg -y -i input.mp4 -vf "crop=in_h*9/16:in_h,scale=1080:1920" output.mp4
```

## Run Locally

### Backend

```
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Worker

```
cd backend
celery -A app.workers.tasks.celery_app worker --loglevel=info
```

### Frontend

```
cd frontend
npm install
npm run dev
```

### Docker Compose

```
cd infra
docker compose up --build
```

## Notes

- Supports up to 1 hour videos in settings (`max_video_minutes`).
- Clips are labeled as **AI Estimated Viral Moments** by default.
