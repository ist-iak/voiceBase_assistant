import pyttsx3
from pydub import AudioSegment
from pydub.effects import low_pass_filter
import os

engine = pyttsx3.init()
engine.setProperty("rate", 110)
engine.setProperty("volume", 1.0)

def venom_speak(text):
    engine.save_to_file(text, "raw.wav")
    engine.runAndWait()

    sound = AudioSegment.from_wav("raw.wav")

    sound = low_pass_filter(sound, 700)
    sound = sound - 5
    sound = sound._spawn(
        sound.raw_data,
        overrides={"frame_rate": int(sound.frame_rate * 0.75)}
    ).set_frame_rate(44100)

    sound.export("venom.wav", format="wav")
    os.system('ffplay -nodisp -autoexit venom.wav')

venom_speak("Welcome home, Istiak.")
