import cv2
import mediapipe as mp
import numpy as np
import win32com.client

# ========= CONFIG =========
CAM_INDEX = 0
THRESHOLD = 0.35
# ==========================

# ---- Load identity ----
identity = np.load("identity.npy")

# ---- FaceMesh ----
mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=False
)

# ---- Windows SAPI (DIRECT) ----
speaker = win32com.client.Dispatch("SAPI.SpVoice")

def speak(text):
    print("Assistant:", text)
    speaker.Speak(text)

# ---- Chatbot ----
def chatbot_reply(text):
    t = text.lower()

    if any(w in t for w in ["hi", "hello", "hey"]):
        return "Hello"
    if "how are you" in t:
        return "I am doing fine"
    if "what are you" in t:
        return "I am your personal assistant"
    if "who am i" in t:
        return "You are Istiak"
    if "bye" in t:
        return "See you later"

    return "Okay"

# ---- Camera ----
cap = cv2.VideoCapture(CAM_INDEX)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

face_present = False
user_text = ""

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = frame.copy()
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    you_here = False
    label = "Unknown"

    if results.multi_face_landmarks:
        lm = results.multi_face_landmarks[0].landmark
        vec = []
        for p in lm:
            vec.extend([p.x, p.y, p.z])
        vec = np.array(vec)
        vec = vec / np.linalg.norm(vec)

        if np.linalg.norm(vec - identity) < THRESHOLD:
            you_here = True
            label = "Istiak"

    # ---- Greeting ----
    if you_here and not face_present:
        speak("Hello Istiak")
        face_present = True
        user_text = ""

    if not you_here:
        face_present = False
        user_text = ""

    # ---- UI ----
    cv2.rectangle(frame, (10, 420), (630, 470), (50, 50, 50), -1)
    cv2.putText(frame, "You: " + user_text, (20, 455),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)

    cv2.putText(frame, label, (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0,255,0), 2)

    cv2.imshow("AI Assistant (SAPI)", frame)

    key = cv2.waitKey(1)

    if key == 13 and you_here:  # ENTER
        if user_text.strip():
            reply = chatbot_reply(user_text)
            speak(reply)
            user_text = ""

    elif key == 8:  # BACKSPACE
        user_text = user_text[:-1]

    elif 32 <= key <= 126:
        user_text += chr(key)

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
