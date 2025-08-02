from pyannote.audio import Pipeline

def diarization(audio_path, output_path):
    print("Loading audio...")
    diarization_pipeline = Pipeline.from_pretrained("collinbarnwell/pyannote-speaker-diarization-31")
    diarization = diarization_pipeline(audio_path)

    print("Saving speaker segments...")
    with open(output_path, 'w') as f:
        for turn, _, speaker in diarization.itertracks(yield_label=True):
            f.write(f"Speaker {speaker} speaks from {turn.start:.1f}s to {turn.end:.1f}s\n")

if __name__ == "__main__":
    import sys
    audio_path = sys.argv[1]
    output_path = sys.argv[2]
    diarization(audio_path, output_path)
