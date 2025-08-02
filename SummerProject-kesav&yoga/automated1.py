import subprocess
import os
import shutil

def run_command(command):
    print(f"Executing: {command}")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode == 0:
        print("Success")
    else:
        print("Failed")
        print(f"Error: {result.stderr}")

def validate_path(path, path_type="file"):
    if path_type == "file" and not os.path.isfile(path):
        print(f"File not found: {path}")
        return False
    elif path_type == "directory" and not os.path.isdir(path):
        print(f"Directory not found: {path}")
        return False
    return True

def create_directory(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)
        print(f"Directory created: {directory}")
    else:
        print(f"Directory already exists: {directory}")

def copy_file(src, dest):
    try:
        shutil.copy(src, dest)
        print(f"Copied {src} to {dest}")
    except Exception as e:
        print(f"Failed to copy {src} to {dest}: {e}")

def segment_videos(video_path, output_dir):
    if not validate_path(video_path, "file") or not validate_path(output_dir, "directory"):
        return
    command = f"python C:\\Users\\kesav\\Documents\\summer_project\\segment_videos.py \"{video_path}\" \"{output_dir}\""
    run_command(command)

def convert_clips_to_wav(clips_dir):
    if not validate_path(clips_dir, "directory"):
        return
    command = f"python C:\\Users\\kesav\\Documents\\summer_project\\convert_clips_to_wav.py \"{clips_dir}\""
    run_command(command)

def transcribe_and_translate(clips_dir):
    if not validate_path(clips_dir, "directory"):
        return
    command = f"python C:\\Users\\kesav\\Documents\\summer_project\\transcribe_and_translate.py \"{clips_dir}\""
    run_command(command)

def organize_data(clips_dir, season, episode):
    if not validate_path(clips_dir, "directory"):
        return
    command = f"python C:\\Users\\kesav\\Documents\\summer_project\\organize_data.py \"{clips_dir}\" {season} {episode}"
    run_command(command)



def save_to_excel(clips_dir, output_file):
    if not validate_path(clips_dir, "directory"):
        return
    output_dir = os.path.dirname(output_file)
    if not validate_path(output_dir, "directory"):
        return
    command = f"python C:\\Users\\kesav\\Documents\\summer_project\\save_to_excel.py \"{clips_dir}\" \"{output_file}\""
    run_command(command)

def main():
    video_path = r"C:\Users\kesav\Downloads\svu_ep762.mp4"
    clips_dir = r"C:\Users\kesav\Documents\summer_project\OutputFiles_svu"
    season = "02"
    episode = "0762"
    output_file = r"C:\Users\kesav\Documents\summer_project\OutputFiles_svu\tamil_show_dataset.xlsx"

    # Ensure output directory exists
    create_directory(clips_dir)
    
    # Add required files to the directory (assuming these files exist at specified paths)
    wav_file_path = r"path_to_your_wav_file"  # Change this to the actual path of the .wav file
    transcript_file_path = r"path_to_your_transcript_file"  # Change this to the actual path of the transcripted .txt file

    copy_file(video_path, clips_dir)
    copy_file(wav_file_path, clips_dir)
    copy_file(transcript_file_path, clips_dir)

    segment_videos(video_path, clips_dir)
    convert_clips_to_wav(clips_dir)
    transcribe_and_translate(clips_dir)
    organize_data(clips_dir, season, episode)
    save_to_excel(clips_dir, output_file)

if __name__ == "__main__":
    main()
