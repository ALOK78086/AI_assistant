import speech_recognition as sr
import edge_tts
import asyncio
from playsound import playsound
import os
#VOICE = "en-IN-NeerjaNeural"
VOICE = "en-US-AriaNeural"
#VOICE = "en-US-JennyNeural"

def speak(text):
    print("sapana:", text)

    file = "sapana_voice.mp3"

    async def make_voice():
        communicate = edge_tts.Communicate(text=str(text), voice=VOICE)
        await communicate.save(file)

    asyncio.run(make_voice())
    playsound(file)

    if os.path.exists(file):
        os.remove(file)

def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("sapana: Sun rahi hoon...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio, language="hi-IN")
        print("Tum:", text)
        return text
    except:
        return ""