import cv2
import os

face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

if not os.path.exists("captured_faces"):
    os.makedirs("captured_faces")

cap = cv2.VideoCapture(0)

face_saved = False  # track if already saved

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x,y), (x+w, y+h), (255, 0, 0), 2)

    cv2.putText(frame, "Press 's' to capture", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.imshow("Face Detection", frame)

    key = cv2.waitKey(1) & 0xFF

    # Press 's' to save ONE image
    if key == ord('s') and not face_saved:
        if len(faces) > 0:
            (x, y, w, h) = faces[0]
            face = frame[y:y+h, x:x+w]
            cv2.imwrite("captured_faces/face.jpg", face)
            print("Face saved!")
            face_saved = True

    # Press 'q' to quit
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()