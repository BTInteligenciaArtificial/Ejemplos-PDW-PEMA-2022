# Detector de Poses en Tiempo Real — YOLOv8-Pose + Flask

Toma video de tu webcam, detecta los 17 puntos (keypoints) del cuerpo humano
con YOLOv8-Pose y transmite los frames anotados al navegador.

## Estructura
```
detector-poses-yolo/
├── static/style.css
├── templates/index.html
├── app.py               # servidor Flask: rutas "/" y "/video_feed"
├── yolov8n-pose.pt      # modelo preentrenado (variante "nano")
└── requirements.txt
```

## Cómo ejecutarlo
```bash
python -m venv venv
# Windows:      venv\Scripts\activate
# macOS/Linux:  source venv/bin/activate

pip install -r requirements.txt
python app.py
```
Abre http://127.0.0.1:5001 y permite el acceso a la cámara si el sistema lo pide.

- La instalación de `ultralytics` descarga PyTorch (varios cientos de MB); tarda.
- Si `yolov8n-pose.pt` no estuviera en la carpeta, ultralytics lo descarga solo la primera vez.
- Solo una aplicación puede usar la webcam a la vez: cierra Zoom, Teams, etc.
- Si la cámara no abre en Windows, cambia en `app.py` `cv2.VideoCapture(0)` por
  `cv2.VideoCapture(0, cv2.CAP_DSHOW)`, o prueba el índice `1`.
- Este proyecto usa la cámara del equipo que corre el servidor, por eso **no**
  funciona en Hugging Face Spaces (lo indica el manual, pág. 143).

## Para experimentar: coordenadas de los keypoints (manual, pág. 139)
Dentro de `generate_frames()`, después de `results = model(frame, ...)`:
```python
if results[0].keypoints is not None and len(results[0].keypoints.data) > 0:
    kp = results[0].keypoints.data[0]   # 17 puntos de la primera persona
    hombro_izq = kp[5]
    hombro_der = kp[6]
    x, y, conf = float(hombro_izq[0]), float(hombro_izq[1]), float(hombro_izq[2])
```
Con esas coordenadas puedes calcular distancias euclidianas entre puntos para
reconocer gestos.
