from flask import Flask, Response, render_template
import cv2
from ultralytics import YOLO

app = Flask(__name__)

# El modelo se carga UNA sola vez, al arrancar el servidor
model = YOLO("yolov8n-pose.pt")


def generate_frames():
    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Detectar poses y dibujar los puntos del cuerpo sobre el frame
        results = model(frame, verbose=False)
        annotated = results[0].plot()

        # Convertir el frame anotado a JPG y enviarlo como parte del flujo
        _, buffer = cv2.imencode(".jpg", annotated)
        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" + buffer.tobytes() + b"\r\n"
        )
    cap.release()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(), mimetype="multipart/x-mixed-replace; boundary=frame"
    )


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5001)
