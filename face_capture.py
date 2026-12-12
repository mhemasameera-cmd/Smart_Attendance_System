
import cv2
import os

# Project folder location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Photo save folder
SAVE_DIR = os.path.join(BASE_DIR, "student_images")
os.makedirs(SAVE_DIR, exist_ok=True)

# Student ID
student_id = input("Enter Student ID: ").strip()

if not student_id:
    print("Student ID cannot be empty!")
    exit()

# Photo file path
photo_path = os.path.join(SAVE_DIR, student_id + ".jpg")

# Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Webcam not detected!")
    exit()

print("Webcam opened successfully!")
print("Press S to capture photo")
print("Press Q to quit")

while True:
    success, frame = camera.read()

    if not success:
        print("Unable to read webcam!")
        break

    cv2.imshow("Student Face Capture", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s') or key == ord('S'):
        saved = cv2.imwrite(photo_path, frame)

        if saved:
            print("Photo saved successfully!")
            print("Saved location:", photo_path)
        else:
            print("Photo could not be saved!")

        break

    elif key == ord('q') or key == ord('Q'):
        print("Capture cancelled!")
        break

camera.release()
cv2.destroyAllWindows()
