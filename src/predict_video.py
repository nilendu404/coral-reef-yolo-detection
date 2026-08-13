from ultralytics import YOLO

# Load trained model
model = YOLO("weights/best.pt")

# Detect objects in underwater video
model.predict(
    source="demo/input.mp4",
    conf=0.16,
    imgsz=640,
    save=True,
    show=True
)