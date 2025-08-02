import os
import subprocess
import pandas as pd

def validate_path(path, type):
    if type == "file":
        return os.path.isfile(path)
    elif type == "directory":
        return os.path.isdir(path)
    else:
        return False

def run_command(command):
    print(f"Executing: {command}")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode == 0:
        print("Success")
    else:
        print("Failed")
        print(f"Error: {result.stderr}")

def main(source_path, output_path, season_no, episode_no):
    # Step 1: Segment the video
    print("Step 1: Segmenting video...")
    segment_video_command = f"python segment_video.py \"{source_path}\" \"{output_path}\" \"[]\""
    run_command(segment_video_command)

    # Step 2: Convert MP4 to WAV
    print("Step 2: Converting MP4 to WAV...")
    mp4_to_wav_command = f"python mp4_to_wav.py \"{source_path}\" \"{output_path}\""
    run_command(mp4_to_wav_command)

    # Step 3: Create folder for segmented videos and audio
    print("Step 3: Creating folder for segmented videos and audio...")
    folder_path = os.path.join(output_path, f"svu_episode_{season_no}_{episode_no}")
    create_folder_command = f"python create_folder.py \"{folder_path}\""
    run_command(create_folder_command)

    # Step 4: Diarization
    print("Step 4: Performing diarization...")
    diarization_output = os.path.join(output_path, f"diarization_output_{season_no}_{episode_no}.txt")
    diarization_command = f"python diarization.py \"{output_path}\" \"{diarization_output}\""
    run_command(diarization_command)

    # Step 5: Transcription
    print("Step 5: Performing transcription...")
    transcription_output = os.path.join(output_path, f"transcription_{season_no}_{episode_no}.txt")
    transcription_command = f"python transcription.py \"{output_path}\" \"{transcription_output}\""
    run_command(transcription_command)

    # Step 6: Emotion and sentiment analysis
    print("Step 6: Performing emotion and sentiment analysis...")
    emotion_sentiment_output = os.path.join(output_path, f"emotion_sentiment_{season_no}_{episode_no}.txt")
    emotion_sentiment_command = f"python emotion_sentiment_analysis.py \"{transcription_output}\" \"{emotion_sentiment_output}\""
    run_command(emotion_sentiment_command)

    # Step 7: Export to Excel
    print("Step 7: Exporting data to Excel...")
    data = pd.DataFrame({
        "s.no": [1],
        "utterance": ["Sample utterance"],
        "speaker": ["Speaker1"],
        "emotion": ["happy"],
        "sentiment": ["positive"],
        "dialogue_id": [1],
        "utterance_id": [1],
        "season": [season_no],
        "episode": [episode_no],
        "start_time": ["00:00:00"],
        "end_time": ["00:01:00"]
    })
    excel_output_file = os.path.join(output_path, f"svu_episode_{season_no}_{episode_no}_analysis.xlsx")
    export_to_excel_command = f"python export_to_excel.py \"{data}\" \"{excel_output_file}\""
    run_command(export_to_excel_command)

if __name__ == "__main__":
    source_path = r"C:\Users\kesav\Downloads\svu_ep762.mp4"
    output_path = r"C:\Users\kesav\Documents\summer_project\OutputFiles_svu"
    season_no = 7
    episode_no = 762
    main(source_path, output_path, season_no, episode_no)
