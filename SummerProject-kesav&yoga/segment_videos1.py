import sys
import os
from moviepy.video.io.ffmpeg_tools import ffmpeg_extract_subclip
from moviepy.editor import VideoFileClip

def segment_videos(video_path, output_dir, clip_duration=60):
    os.makedirs(output_dir, exist_ok=True)
    video_basename = os.path.basename(video_path).split('.')[0]
    video = VideoFileClip(video_path)
    duration = int(video.duration)
    for start in range(0, duration, clip_duration):
        end = min(start + clip_duration, duration)
        output_path = os.path.join(output_dir, f"{video_basename}_clip_{start}_{end}.mp4")
        ffmpeg_extract_subclip(video_path, start, end, targetname=output_path)

if __name__ == "__main__":
    segment_videos(sys.argv[1], sys.argv[2])
