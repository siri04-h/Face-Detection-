import cv2
import face_recognition
import os
import numpy as np
from datetime import datetime
import mediapipe as mp

# Mediapipe setup
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh()

# Dataset
dataset_path = "dataset"
known_encodings = []
known_names = []

for person_name in os.listdir(dataset_path):
    person_folder = os.path.join(dataset_path, person_name)

    for image_name in os.listdir(person_folder):
        image_path = os.path.join(person_folder, image_name)
        image = face_recognition.load_image_file(image_path)
        encoding = face_recognition.face_encodings(image)

        if len(encoding) > 0:
            known_encodings.append(encoding[0])
            known_names.append(person_name)

print("Dataset loaded!")

# Attendance
def mark_attendance(name):
    with open("attendance.csv", "a+") as f:
        f.seek(0)
        data = f.readlines()
        names = [line.split(",")[0] for line in data]

        if name not in names:
            now = datetime.now()
            f.write(f"{name},{now.strftime('%H:%M:%S')}\n")

# Blink tracking
blink_status = {}
eye_closed_frames = {}

# Webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    faces = face_recognition.face_locations(rgb)
    encodings = face_recognition.face_encodings(rgb, faces)

    results = face_mesh.process(rgb)

    for encoding, face in zip(encodings, faces):
        matches = face_recognition.compare_faces(known_encodings, encoding)
        distances = face_recognition.face_distance(known_encodings, encoding)

        name = "Unknown"

        if len(distances) > 0:
            best_match = np.argmin(distances)
            if matches[best_match]:
                name = known_names[best_match]

        top, right, bottom, left = face

        # Blink detection
        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                # Eye landmarks
                left_eye = face_landmarks.landmark[159]
                right_eye = face_landmarks.landmark[386]

                eye_distance = abs(left_eye.y - right_eye.y)

                if name not in eye_closed_frames:
                    eye_closed_frames[name] = 0
                    blink_status[name] = False

                # If eyes closed
                if eye_distance < 0.01:
                    eye_closed_frames[name] += 1
                else:
                    if eye_closed_frames[name] > 2:
                        blink_status[name] = True
                    eye_closed_frames[name] = 0

        # Mark attendance ONLY after blink
        if name != "Unknown" and blink_status.get(name, False):
            mark_attendance(name)
            blink_status[name] = False  # reset

        # Draw box
        cv2.rectangle(frame, (left, top), (right, bottom), (0,255,0), 2)
        cv2.putText(frame, name, (left, top - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)

    cv2.imshow("Secure Attendance", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()