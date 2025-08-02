import sys
import os
from pyAudioAnalysis import audioSegmentation as aS

def recognize_speaker(wav_path):
    [flagsInd, classesAll, acc, CM] = aS.mtFileClassification(wav_path, "svmModel", "svm")
    return classesAll

if __name__ == "__main__":
    clips_dir = sys.argv[1]
    for wav_file in os.listdir(clips_dir):
        if wav_file.endswith(".wav"):
            wav_path = os.path.join(clips_dir, wav_file)
            speakers = recognize_speaker(wav_path)
            with open(os.path.join(clips_dir, wav_file.replace(".wav", "_speakers.txt")), "w") as f:
                f.write(f"Speakers: {speakers}\n")
