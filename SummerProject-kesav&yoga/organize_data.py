import sys
import os
import shutil

def organize_data(clips_dir, season, episode):
    for idx, wav_file in enumerate(os.listdir(clips_dir)):
        if wav_file.endswith(".wav"):
            dialogue_id = idx // 10
            utterance_id = idx % 10
            folder_name = f"svu_{season}_{episode}_{dialogue_id}_{utterance_id}"
            folder_path = os.path.join(clips_dir, folder_name)
            os.makedirs(folder_path, exist_ok=True)
            video_file = wav_file.replace(".wav", ".mp4")
            shutil.move(os.path.join(clips_dir, wav_file), folder_path)
            shutil.move(os.path.join(clips_dir, video_file), folder_path)
            transcription_file = wav_file.replace(".wav", ".txt")
            shutil.move(os.path.join(clips_dir, transcription_file), folder_path)

if __name__ == "__main__":
    organize_data(sys.argv[1], sys.argv[2], sys.argv[3])
