import cv2
import mediapipe as mp
import numpy as np
import whisper
import sounddevice as sd
import win32com.client
import time

# ========= CONFIG =========
CAM_INDEX = 0
THRESHOLD = 0.35
LISTEN_SECONDS = 4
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

# ---- Whisper ----
model = whisper.load_model("base")

def listen():
    fs = 16000
    audio = sd.rec(
        int(LISTEN_SECONDS * fs),
        samplerate=fs,
        channels=1,
        dtype="float32"
    )
    sd.wait()
    audio = audio.flatten()

    result = model.transcribe(audio, fp16=False)
    return result["text"].lower().strip()

# ---- Windows Speech (SAPI) ----
speaker = win32com.client.Dispatch("SAPI.SpVoice")

def speak(text):
    print("Assistant:", text)
    speaker.Speak(text)

# ---- Chatbot Brain ----
def chatbot_reply(text):
    if not text:
        return None

    if any(w in text for w in ["hi", "hello", "hey"]):
        return "Hello"

    if "how are you" in text:
        return "I am doing fine"

    if "what are you" in text:
        return "I am your personal assistant"

    if "who am i" in text:
        return "You are Istiak"

    if "bye" in text or "goodbye" in text:
        return "See you later"

    return "Okay"

# ---- Camera ----
cap = cv2.VideoCapture(CAM_INDEX)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

face_present = False
last_listen_time = 0
LISTEN_COOLDOWN = 2  # seconds

while True:
    ret, frame = cap.read()
    if not ret:
        break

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
        last_listen_time = time.time()

    # ---- Voice Interaction ----
    if you_here and face_present:
        if time.time() - last_listen_time > LISTEN_COOLDOWN:
            text = listen()
            print("You said:", text)

            reply = chatbot_reply(text)
            if reply:
                speak(reply)

            last_listen_time = time.time()

    # ---- Reset ----
    if not you_here:
        face_present = False

    # ---- UI ----
    cv2.putText(frame, label, (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0,255,0), 2)

    cv2.imshow("Voice Assistant", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
