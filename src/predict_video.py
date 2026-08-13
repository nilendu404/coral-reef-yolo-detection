import argparse
from ultralytics import YOLO

parser = argparse.ArgumentParser(description="Run coral detection on an underwater video.")
parser.add_argument("--source", required=True, help="Input video path")
parser.add_argument("--model", default="weights/best.pt", help="YOLO weights")
parser.add_argument("--conf", type=float, default=0.25, help="Confidence threshold")
args = parser.parse_args()

model = YOLO(args.model)

model.predict(
    source=args.source,
    conf=args.conf,
    imgsz=640,
    save=True,
    show=True,
)
