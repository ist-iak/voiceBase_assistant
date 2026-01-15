import cv2
import mediapipe as mp
import numpy as np

CAM_INDEX = 0
THRESHOLD = 0.35   # correct range after normalization

identity = np.load("identity.npy")

mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=False
)

cap = cv2.VideoCapture(CAM_INDEX)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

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

        # 🔑 NORMALIZE LIVE VECTOR
        vec = vec / np.linalg.norm(vec)

        dist = np.linalg.norm(vec - identity)
        print(dist)  # debug

        if dist < THRESHOLD:
            label = "Istiak"

    cv2.putText(frame, label, (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0,255,0), 2)

    cv2.imshow("Face Recognition", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
