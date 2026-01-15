import cv2
import mediapipe as mp
import numpy as np

CAM_INDEX = 0
TARGET = 25

mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=False   # <<< IMPORTANT
)

cap = cv2.VideoCapture(CAM_INDEX)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

embeddings = []
count = 0

print("Press C to capture | Q to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = frame.copy()   # <<< CRITICAL FIX
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:
        cv2.putText(frame, "FACE OK", (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
    else:
        cv2.putText(frame, "NO FACE", (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

    cv2.putText(frame, f"{count}/{TARGET}", (20,80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,0), 2)

    cv2.imshow("Capture Embeddings", frame)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('c') and results.multi_face_landmarks:
        lm = results.multi_face_landmarks[0].landmark
        vec = []
        for p in lm:
            vec.extend([p.x, p.y, p.z])

        embeddings.append(vec)
        count += 1
        print("Captured", count)

        if count >= TARGET:
            break

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

np.save("face_embeddings.npy", np.array(embeddings))
print("Saved face_embeddings.npy")
