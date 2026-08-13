from ultralytics import YOLO

# Load pretrained YOLO model
model = YOLO("yolov8m.pt")

# Train on coral reef dataset
model.train(
    data="configs/data.yaml",
    epochs=100,
    imgsz=640,
    batch=2,
    device=0,
    workers=2,
    project="runs",
    name="coral_detection"
)