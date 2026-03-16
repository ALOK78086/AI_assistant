import time
from camera import detect_emotion

last_emotion = None

def check_emotion():

    global last_emotion

    emotion = detect_emotion()

    if emotion != last_emotion:

        last_emotion = emotion
        return emotion

    return None