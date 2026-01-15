import cv2
import mediapipe as mp
import numpy as np
import pyttsx3
from pydub import AudioSegment
from pydub.effects import low_pass_filter
import os
import time

# ========= CONFIG =========
CAM_INDEX = 0
THRESHOLD = 0.35
# ==========================

# ---- Load identity ----
identity = np.load("identity.npy")

# ---- MediaPipe FaceMesh ----
mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=False
)

# ---- Venom Voice ----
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

# ---- Camera ----
cap = cv2.VideoCapture(CAM_INDEX)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# ---- Presence State ----
face_present = False   # tracks if YOU are currently in frame

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = frame.copy()
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    label = "Unknown"
    current_frame_has_you = False

    if results.multi_face_landmarks:
        lm = results.multi_face_landmarks[0].landmark
        vec = []
        for p in lm:
            vec.extend([p.x, p.y, p.z])
        vec = np.array(vec)
        vec = vec / np.linalg.norm(vec)

        dist = np.linalg.norm(vec - identity)

        if dist < THRESHOLD:
            label = "Istiak"
            current_frame_has_you = True

    # ---- GREETING LOGIC ----
    if current_frame_has_you and not face_present:
        venom_speak("Welcome home, Istiak.")
        face_present = True

    if not current_frame_has_you:
        face_present = False

    # ---- UI ----
    cv2.putText(frame, label, (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0,255,0), 2)

    cv2.imshow("VENOM ASSISTANT", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
