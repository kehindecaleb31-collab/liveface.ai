import cv2
import sys

APP_NAME = "LiveFace AI Studio"

def main():
    print("=" * 45)
    print("       LIVEFACE AI STUDIO")
    print("=" * 45)
    print("Starting webcam...")

    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not camera.isOpened():
        print("Camera not found.")
        print("Check your webcam permissions and connection.")
        return

    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    print("Camera connected successfully.")
    print("Press Q to close the preview.")

    while True:
        success, frame = camera.read()

        if not success:
            print("Unable to read camera.")
            break

        cv2.putText(
            frame,
            "LIVEFACE AI - CAMERA PREVIEW",
            (25, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "Preview only - no face transformation active",
            (25, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        cv2.imshow(APP_NAME, frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()
    cv2.destroyAllWindows()
    print("LiveFace AI closed.")

if __name__ == "__main__":
    main()
