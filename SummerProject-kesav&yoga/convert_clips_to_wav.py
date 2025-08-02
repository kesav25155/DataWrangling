import sys
import os
import subprocess

def convert_to_wav(mp4_path, wav_path):
    print(f"Converting {mp4_path} to {wav_path}...")
    subprocess.run(["ffmpeg", "-i", mp4_path, wav_path])

if __name__ == "__main__":
    mp4_path = sys.argv[1]
    wav_path = sys.argv[2]
    convert_to_wav(mp4_path, wav_path)
