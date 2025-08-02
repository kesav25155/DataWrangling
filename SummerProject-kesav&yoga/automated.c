import os

def segment_videos(video_path, output_dir):
    command = f"python3 segment_videos.py {video_path} {output_dir}"
    os.system(command)

def convert_clips_to_wav(clips_dir):
    command = f"python3 convert_clips_to_wav.py {clips_dir}"
    os.system(command)

def transcribe_and_translate(clips_dir):
    command = f"python3 transcribe_and_translate.py {clips_dir}"
    os.system(command)

def organize_data(clips_dir, season, episode):
    command = f"python3 organize_data.py {clips_dir} {season} {episode}"
    os.system(command)

def recognize_speaker(clips_dir):
    command = f"python3 recognize_speaker.py {clips_dir}"
    os.system(command)

def save_to_excel(clips_dir, output_file):
    command = f"python3 save_to_excel.py {clips_dir} {output_file}"
    os.system(command)

def main():
    video_path = "path_to_video.mp4"
    clips_dir = "output_clips"
    season = "01"
    episode = "01"
    output_file = "output.xlsx"

    segment_videos(video_path, clips_dir)
    convert_clips_to_wav(clips_dir)
    transcribe_and_translate(clips_dir)
    organize_data(clips_dir, season, episode)
    recognize_speaker(clips_dir)
    save_to_excel(clips_dir, output_file)

if _name_ == "_main_":
    main()