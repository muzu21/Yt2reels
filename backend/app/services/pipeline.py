from dataclasses import dataclass
from pathlib import Path
from typing import List

from app.core.config import settings
from app.services.viral_scoring import SegmentScore, rank_segments, score_segment


@dataclass
class ClipAsset:
    title: str
    hook: str
    description: str
    hashtags: str
    score: float
    reason: str
    video_path: str
    captions_path: str
    content_pack_path: str


def build_ffmpeg_clip_command(source_path: str, start: float, end: float, output_path: str) -> str:
    return (
        "ffmpeg -y -i {source} -ss {start} -to {end} "
        "-vf 'scale=1080:1920:force_original_aspect_ratio=cover,"
        "crop=1080:1920' -c:v libx264 -c:a aac {output}"
    ).format(source=source_path, start=start, end=end, output=output_path)


def build_caption_burn_command(video_path: str, srt_path: str, output_path: str) -> str:
    return (
        "ffmpeg -y -i {video} -vf "
        "\"subtitles={srt}:force_style='Fontsize=28,PrimaryColour=&H00FFFFFF,"
        "OutlineColour=&H00000000,BorderStyle=3'\" {output}"
    ).format(video=video_path, srt=srt_path, output=output_path)


def build_vertical_crop_command(source_path: str, output_path: str) -> str:
    return (
        "ffmpeg -y -i {source} -vf "
        "\"crop=in_h*9/16:in_h,scale=1080:1920\" {output}"
    ).format(source=source_path, output=output_path)


def run_pipeline(transcript_segments: List[str], reel_count: int) -> List[ClipAsset]:
    media_root = Path(settings.media_root)
    media_root.mkdir(parents=True, exist_ok=True)

    scored_segments = [score_segment(text=segment, energy=1.0) for segment in transcript_segments]
    ranked = rank_segments(scored_segments, limit=reel_count)

    clips: List[ClipAsset] = []
    for index, segment in enumerate(ranked, start=1):
        title = f"AI Estimated Viral Moment #{index}"
        hook = segment.text.split(".")[0].strip()
        description = "Auto-generated from AI estimated viral moments."
        hashtags = "#reels #viral #creator #ai #content"
        reason = "Hook + value + emotion"
        video_path = str(media_root / f"clip_{index}.mp4")
        captions_path = str(media_root / f"clip_{index}.srt")
        content_pack_path = str(media_root / f"clip_{index}.json")
        clips.append(
            ClipAsset(
                title=title,
                hook=hook,
                description=description,
                hashtags=hashtags,
                score=segment.total,
                reason=reason,
                video_path=video_path,
                captions_path=captions_path,
                content_pack_path=content_pack_path,
            )
        )
    return clips
