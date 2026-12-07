import cv2
import mediapipe as mp
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk


class LiveFaceAI:
    def __init__(self, root):
        self.root = root
        self.root.title("LiveFace AI Studio")
        self.root.geometry("1000x700")
        self.root.configure(bg="#101525")

        self.camera = None
        self.running = False

        self.mp_face = mp.solutions.face_detection
        self.detector = self.mp_face.FaceDetection(
            model_selection=0,
            min_detection_confidence=0.6
        )

        title = tk.Label(
            root,
            text="LIVEFACE AI STUDIO",
            font=("Arial", 25, "bold"),
            bg="#101525",
            fg="#8fa5ff"
        )
        title.pack(pady=20)

        self.preview = tk.Label(
            root,
            text="Camera is turned off",
            bg="#080d18",
            fg="white",
            width=85,
            height=25
        )
        self.preview.pack(pady=15)

        controls = tk.Frame(root, bg="#101525")
        controls.pack(pady=15)

        ttk.Button(
            controls,
            text="Start Camera",
            command=self.start_camera
        ).pack(side="left", padx=10)

        ttk.Button(
            controls,
            text="Stop Camera",
            command=self.stop_camera
        ).pack(side="left", padx=10)

        self.status = tk.Label(
            root,
            text="Ready",
            bg="#101525",
            fg="#aab8d8"
        )
        self.status.pack(pady=10)

        self.root.protocol("WM_DELETE_WINDOW", self.close)

    def start_camera(self):
        if self.running:
            return

        self.camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

        if not self.camera.isOpened():
            self.status.config(text="Camera unavailable")
            return

        self.running = True
        self.status.config(text="Camera running")
        self.update_frame()

    def update_frame(self):
        if not self.running:
            return

        success, frame = self.camera.read()

        if success:
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            results = self.detector.process(rgb)

            if results.detections:
                for detection in results.detections:
                    box = detection.location_data.relative_bounding_box
                    h, w, _ = frame.shape

                    x = int(box.xmin * w)
                    y = int(box.ymin * h)
                    bw = int(box.width * w)
                    bh = int(box.height * h)

                    cv2.rectangle(
                        frame,
                        (x, y),
                        (x + bw, y + bh),
                        (0, 255, 0),
                        2
                    )

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image = Image.fromarray(rgb)
            image.thumbnail((850, 480))

            photo = ImageTk.PhotoImage(image)

            self.preview.config(image=photo, text="")
            self.preview.image = photo

        self.root.after(15, self.update_frame)

    def stop_camera(self):
        self.running = False

        if self.camera:
            self.camera.release()
            self.camera = None

        self.preview.config(image="", text="Camera is turned off")
        self.preview.image = None
        self.status.config(text="Camera stopped")

    def close(self):
        self.stop_camera()
        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    app = LiveFaceAI(window)
    window.mainloop()
