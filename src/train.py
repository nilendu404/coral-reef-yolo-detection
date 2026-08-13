from ultralytics import YOLO

# YOLOv8 Medium experiment described in the project report.
model = YOLO("yolov8m.pt")

model.train(
    data="configs/data.yaml",
    epochs=50,
    imgsz=640,
    device=0,
    project="runs",
    name="coral_yolov8m",
)
