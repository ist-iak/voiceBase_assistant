import cv2
import mediapipe as mp
import numpy as np
import pyttsx3
import time

CAM_INDEX = 0
THRESHOLD = 0.35
COOLDOWN = 10   # seconds between greetings

identity = np.load("identity.npy")

mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=False
)

engine = pyttsx3.init()
engine.setProperty("rate", 160)

cap = cv2.VideoCapture(CAM_INDEX)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

last_spoken = 0
seen_before = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = frame.copy()
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    label = "Unknown"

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

            now = time.time()
            if not seen_before or (now - last_spoken) > COOLDOWN:
                engine.say("Whatup Dude")
                engine.runAndWait()
                last_spoken = now
                seen_before = True
        else:
            seen_before = False

    cv2.putText(frame, label, (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0,255,0), 2)

    cv2.imshow("Assistant", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
