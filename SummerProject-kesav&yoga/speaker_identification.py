from pyAudioAnalysis import audioSegmentation as aS

def speaker_diarization(audio_file_path, n_speakers):
    # Perform speaker diarization
    segments, _, _, _ = aS.speaker_diarization(audio_file_path, n_speakers, mid_window=2.0, mid_step=0.2)

    # Process segmentation results
    segments = [(segments[i], segments[i+1]) for i in range(len(segments)-1)]

    print(f"Detected {len(segments)} segments with different speakers.")

    # Print or store identified segments
    for i, (start_frame, end_frame) in enumerate(segments):
        print(f"Segment {i+1}: Speaker {i % n_speakers + 1}, Start Frame: {start_frame}, End Frame: {end_frame}")

if __name__ == "__main__":
    audio_file_path = r"C:\Users\kesav\Documents\SummerProject-kesav&yoga\svu_dialogue_55_2227.13_2287.13TEMP_MPY_wvf_snd.mp3"
    n_speakers = 2  # Adjust based on the expected number of speakers
    speaker_diarization(audio_file_path, n_speakers)
