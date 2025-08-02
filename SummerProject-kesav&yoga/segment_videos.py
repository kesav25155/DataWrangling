import os
from moviepy.editor import VideoFileClip
from pydub import AudioSegment, silence
from pyAudioAnalysis import audioSegmentation as aS

def extract_audio(video_path, output_audio_path):
    print("Loading video...")
    video = VideoFileClip(video_path)

    print("Extracting audio...")
    video.audio.write_audiofile(output_audio_path, codec='pcm_s16le')  # Ensure PCM 16-bit LE codec
    video.close()

def detect_speech_segments(audio_path):
    print("Loading audio...")
    audio = AudioSegment.from_file(audio_path)

    # Detect non-silent segments
    silent_threshold = -60  # dB
    silent_duration = 2000  # ms

    print("Detecting non-silent segments...")
    nonsilent_ranges = silence.detect_nonsilent(audio, min_silence_len=silent_duration, silence_thresh=silent_threshold)

    # Convert ms to seconds
    nonsilent_ranges = [(start / 1000, end / 1000) for start, end in nonsilent_ranges]
    return nonsilent_ranges

def segment_video(video_path, output_path, nonsilent_ranges, clip_duration=60, initial_start_time=0):
    print("Loading video for segmentation...")
    video = VideoFileClip(video_path)
    video_duration = int(video.duration)

    print("Segmenting video...")
    os.makedirs(output_path, exist_ok=True)
    dialogue_count = 1

    for start, end in nonsilent_ranges:
        start_time = max(start, initial_start_time)
        end_time = min(end, video_duration)
        segment_duration = end_time - start_time

        while segment_duration > clip_duration:
            segmented_video = video.subclip(start_time, start_time + clip_duration)
            output_filename = f"dialogue_{dialogue_count}_{start_time:.2f}_{(start_time + clip_duration):.2f}.mp4"
            final_output_path = os.path.join(output_path, output_filename)

            print(f"Saving segment {dialogue_count}...")
            segmented_video.write_videofile(final_output_path, codec="libx264")

            start_time += clip_duration
            segment_duration -= clip_duration
            dialogue_count += 1

        if segment_duration > 0:
            segmented_video = video.subclip(start_time, end_time)
            output_filename = f"dialogue_{dialogue_count}_{start_time:.2f}_{end_time:.2f}.mp4"
            final_output_path = os.path.join(output_path, output_filename)

            print(f"Saving segment {dialogue_count}...")
            segmented_video.write_videofile(final_output_path, codec="libx264")

            dialogue_count += 1

    print("Video segmentation completed.")
    video.close()

if __name__ == "__main__":
    source_path = r"C:\Users\kesav\Downloads\svu_ep762.mp4"
    output_audio_path = r"C:\Users\kesav\Documents\summer_project\OutputFiles_svu\temp_audio.wav"
    output_video_path = r"C:\Users\kesav\Documents\summer_project\OutputFiles_svu"
    clip_duration = 60
    initial_start_time = 128  # Adjust this according to your specific needs

    # Step 1: Extract audio from video
    extract_audio(source_path, output_audio_path)

    # Step 2: Detect speech segments in the audio
    nonsilent_ranges = detect_speech_segments(output_audio_path)

    # Step 3: Segment the video based on detected speech segments
    segment_video(source_path, output_video_path, nonsilent_ranges, clip_duration, initial_start_time)

    # Clean up temporary audio file
    os.remove(output_audio_path)
