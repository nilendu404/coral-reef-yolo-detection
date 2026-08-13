# Demo

Place a short sample input video here when you want to include one locally.

Large video files are ignored by Git by default.

For inference:

```bash
python src/predict_video.py --model weights/best.pt --source demo/input.mp4 --conf 0.16
```

The annotated output will be written to:

```text
runs/detect/coral_video/
```
