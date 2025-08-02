import sys
import os
import speech_recognition as sr
from googletrans import Translator

def transcribe_and_translate(wav_path):
    recognizer = sr.Recognizer()
    translator = Translator()
    with sr.AudioFile(wav_path) as source:
        audio = recognizer.record(source)
        try:
            text = recognizer.recognize_google(audio, language="ta-IN")
            translated_text = translator.translate(text, src="en", dest="ta").text
            return text, translated_text
        except sr.UnknownValueError:
            return "", ""
        except sr.RequestError as e:
            return "", ""

if __name__ == "__main__":
    clips_dir = sys.argv[1]
    for wav_file in os.listdir(clips_dir):
        if wav_file.endswith(".wav"):
            wav_path = os.path.join(clips_dir, wav_file)
            original_text, translated_text = transcribe_and_translate(wav_path)
            with open(os.path.join(clips_dir, wav_file.replace(".wav", ".txt")), "w") as f:
                f.write(f"Original: {original_text}\nTranslated: {translated_text}\n")
