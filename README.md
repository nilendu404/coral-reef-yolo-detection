# Coral Reef Object Detection using YOLO

A YOLO-based computer vision project for detecting coral reef conditions and underwater objects from images and video.

## Classes

The model detects six classes:

1. Band Disease
2. Bleached Coral
3. Fish
4. Healthy Coral
5. Scuba Diver
6. White Pox Disease

## Project Overview

This project uses the Ultralytics YOLO framework to detect and localize coral health conditions and underwater objects in underwater imagery and video.

The model was trained for 100 epochs at 640x640 resolution and evaluated using precision, recall, F1 score, mAP@50, mAP@50-95, precision-recall curves, confidence curves, and confusion matrices.

## Repository Structure

```text
coral-reef-yolo-detection/
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
│
├── src/
│   ├── train.py
│   └── predict_video.py
│
├── configs/
│   └── data.yaml
│
├── weights/
│   └── README.md
│
├── results/
│   ├── results.png
│   ├── confusion_matrix.png
│   ├── confusion_matrix_normalized.png
│   ├── BoxF1_curve.png
│   ├── BoxP_curve.png
│   ├── BoxPR_curve.png
│   └── BoxR_curve.png
│
└── demo/
    └── README.md
```

## Dataset

The original dataset is not included in this repository because datasets and large media files should not normally be committed to GitHub.

The dataset should be arranged in YOLO detection format:

```text
dataset/
├── images/
│   ├── train/
│   └── val/
└── labels/
    ├── train/
    └── val/
```

Each label file should contain:

```text
class_id x_center y_center width height
```

with normalized coordinates between 0 and 1.

Update `configs/data.yaml` with the path to your local dataset.

## Model

- Framework: Ultralytics YOLO
- Task: Object Detection
- Image size: 640 x 640
- Training epochs: 100
- GPU used for training: NVIDIA Tesla T4
- Classes: 6

## Training Results

The final validation results from the reported experiment were:

| Metric | Score |
|---|---:|
| Precision | 0.359 |
| Recall | 0.438 |
| mAP@50 | 0.319 |
| mAP@50-95 | 0.167 |
| Best overall F1 | 0.34 |

### Per-class mAP@50

| Class | mAP@50 |
|---|---:|
| Band Disease | 0.383 |
| Bleached Coral | 0.505 |
| Fish | 0.266 |
| Healthy Coral | 0.379 |
| Scuba Diver | 0.256 |
| White Pox Disease | 0.122 |

Bleached Coral was the strongest class, while White Pox Disease was the weakest. The dataset is highly imbalanced, with substantially fewer examples of White Pox Disease, Scuba Diver, and Band Disease.

## Evaluation

The project includes:

- Training/validation loss curves
- Precision and recall curves
- Precision-recall curve
- F1-confidence curve
- Confusion matrix
- Normalized confusion matrix
- Dataset label distribution

The evaluation plots are stored in `results/`.

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Training

Update:

```text
configs/data.yaml
```

with your dataset location.

Then run:

```bash
python src/train.py
```

The training script uses the Ultralytics YOLO API and saves results under the configured project directory.

Example:

```bash
python src/train.py --data configs/data.yaml --model yolo11m.pt --epochs 100 --imgsz 640
```

## Video Inference

Place a test video somewhere accessible on your computer and run:

```bash
python src/predict_video.py --model weights/best.pt --source demo/input.mp4 --conf 0.16
```

The default confidence threshold is `0.16` because the F1-confidence curve from this experiment showed its best overall F1 around that threshold.

You can compare different thresholds:

```bash
python src/predict_video.py --model weights/best.pt --source demo/input.mp4 --conf 0.15
python src/predict_video.py --model weights/best.pt --source demo/input.mp4 --conf 0.20
python src/predict_video.py --model weights/best.pt --source demo/input.mp4 --conf 0.25
```

For fewer false positives, increase confidence. For higher recall, decrease confidence.

## Model Weights

The trained `best.pt` file is intentionally not included in this repository by default because model weights can be large.

Put your trained model at:

```text
weights/best.pt
```

Then run the video inference command above.

If you publish the weights separately, add the download location here.

## Limitations

The current model is a research/project prototype rather than a production-ready coral disease detector.

Important limitations identified during evaluation:

- Strong class imbalance
- Very few White Pox Disease examples
- Weak performance on rare classes
- Considerable background/false-positive confusion
- Validation losses increased after the middle portion of training, suggesting overfitting
- mAP@50 plateaued around the 0.30 range

## Future Improvements

- Collect more White Pox Disease samples
- Increase Band Disease and Scuba Diver samples
- Improve annotation consistency
- Balance the classes
- Experiment with augmentation
- Tune confidence and IoU thresholds
- Compare YOLO model sizes/architectures
- Use early stopping based on validation performance
- Evaluate on a completely independent test set
- Investigate false-positive background detections

## Reproducibility

For a reproducible experiment, record:

- Python version
- PyTorch version
- Ultralytics version
- GPU
- Dataset version
- Model checkpoint
- Training parameters
- Random seed

## Resume Description

**Coral Reef Object Detection using YOLO** — Developed and evaluated a YOLO-based underwater object detection system for six coral reef classes, including coral diseases, healthy/bleached coral, fish, and divers. Achieved 0.319 mAP@50 and 0.438 recall, with video inference and detailed error analysis using precision-recall curves and confusion matrices.

## Author

**Your Name**

GitHub: `https://github.com/YOUR_USERNAME/coral-reef-yolo-detection`
