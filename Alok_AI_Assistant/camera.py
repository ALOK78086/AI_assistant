import cv2
import time
from deepface import DeepFace

def detect_emotion():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        return "camera_not_open"

    # camera ko warm-up time do
    time.sleep(2)

    ret = False
    frame = None

    # 10 frames tak try karo
    for _ in range(10):
        ret, frame = cap.read()
        if ret:
            break
        time.sleep(0.2)

    cap.release()

    if not ret or frame is None:
        return "unknown"

    try:
        result = DeepFace.analyze(
            frame,
            actions=["emotion"],
            enforce_detection=False
        )

        if isinstance(result, list):
            return result[0]["dominant_emotion"]
        else:
            return result["dominant_emotion"]

    except Exception as e:
        print("Camera emotion error:", e)
        return "unknown"