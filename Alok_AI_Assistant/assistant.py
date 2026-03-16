import json
import re
from brain import think
from commands import execute
from config import USER_NAME, ASSISTANT_NAME
from voice import speak, listen
from camera import detect_emotion
from emotion_monitor import check_emotion

def extract_json(text):
    try:
        return json.loads(text)
    except:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except:
                return None
    return None

speak(f"Hi {USER_NAME}, main {ASSISTANT_NAME} hoon. Mai ready hoon.")

while True:

    # ---- auto emotion check ----
    emotion = check_emotion()

    if emotion == "sad":
        speak("hmm Alok... tum thode sad lag rahe ho.")
    elif emotion == "happy":
        speak("Alok, tum happy lag rahe ho.")


    # ---- user voice input ----
    user = listen()

    if not user:
        speak("Mujhe theek se sunai nahi diya, ek baar fir bolo.")
        continue

    if user.lower() in ["exit", "bye", "stop", "band ho jao"]:
        speak(f"Bye {USER_NAME}, apna khayal rakhna.")
        break


    # ---- camera emotion check ----
    if "mood" in user or "emotion" in user:
        speak("Thik hai Alok, camera se mood check kar rahi hoon.")
        emotion = detect_emotion()

    if emotion == "happy":
        speak("Alok, tum happy lag rahe ho. Achha lag raha hai.")
    elif emotion == "sad":
        speak("hmm Alok... tum thode sad lag rahe ho, sab thik hai?")
    elif emotion == "angry":
        speak("Alok, lagta hai tum thode gusse me ho. Relax karo.")
    elif emotion == "camera_not_open":
        speak("Camera open nahi ho pa raha.")
    else:
        speak("Mujhe emotion clearly samajh nahi aaya.")

    continue


    result = think(user)
    print("DEBUG result =", result)

    data = extract_json(result)

    if data:
        if data.get("type") == "action":
            action = data.get("action")
            target = data.get("target")
            execute(action, target)
            speak("Thik hai, kar diya.")
        elif data.get("type") == "chat":
            reply = data.get("reply", "Thik hai.")
            speak(reply)
        else:
            speak("Mujhe samajhne me thoda issue hua.")
    else:
        speak(result)