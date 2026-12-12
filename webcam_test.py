
import cv2

# Open laptop webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Webcam not detected!")

else:
    print("Webcam opened successfully!")

    while True:
        success, frame = camera.read()

        if not success:
            print("Unable to read webcam!")
            break

        cv2.imshow("Smart Attendance - Webcam", frame)

        # Press Q to close webcam
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()

print("Webcam closed!")
