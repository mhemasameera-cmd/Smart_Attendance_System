
import cv2
import os
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "student_images")

# Face detector
cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
face_detector = cv2.CascadeClassifier(cascade_path)

recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []

# Read student photos
for filename in os.listdir(IMAGE_DIR):

    if filename.lower().endswith((".jpg", ".jpeg", ".png")):

        student_id = int(os.path.splitext(filename)[0].split("_")[0])

        image_path = os.path.join(IMAGE_DIR, filename)
        image = cv2.imread(image_path)

        if image is None:
            print("Unable to read:", filename)
            continue

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        detected_faces = face_detector.detectMultiScale(
            gray, scaleFactor=1.1, minNeighbors=5
        )

        if len(detected_faces) == 0:
            print("No face detected in:", filename)
            continue

        # Select largest face
        x, y, w, h = max(detected_faces, key=lambda f: f[2] * f[3])

        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face, (200, 200))

        faces.append(face)
        labels.append(student_id)

        print("Processed:", filename)

if len(faces) == 0:
    print("No face images found. Training stopped.")

else:
    recognizer.train(faces, np.array(labels))
    
    model_path = os.path.join(BASE_DIR, "trainer.yml")
    recognizer.save(model_path)

    print("Face training completed successfully!")
    print("Model saved at:", model_path)
