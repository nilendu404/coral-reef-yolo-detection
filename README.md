# Real-Time Coral Reef Disease Detection with YOLOv8

A computer vision project for detecting **coral health conditions and underwater objects from images and video** using YOLOv8.

The project focuses on automated coral reef monitoring in challenging underwater environments and evaluates multiple YOLOv8 model sizes for multi-class object detection.

## Project Overview

Underwater coral imagery can contain blur, noise, turbidity, low contrast, color distortion, sediment, fish, and divers. These conditions can make automated coral detection difficult.

This project builds a six-class YOLOv8 detection system to identify coral health conditions while also recognizing non-coral objects that may otherwise cause false detections.

### Detection Classes

| Class | Description |
|---|---|
| Healthy Coral | Healthy coral colonies |
| Bleached Coral | Bleached or stressed coral |
| Band Disease | Coral affected by band disease |
| White Pox Disease | Coral affected by white pox disease |
| Fish | Fish / marine creatures |
| Scuba Diver | Divers appearing in underwater scenes |

The **Fish** and **Scuba Diver** classes are included to help distinguish coral from other objects in complex underwater scenes.

---

## Dataset

A custom underwater dataset was created and manually annotated for the project.

| Dataset Information | Value |
|---|---:|
| Original manually annotated images | 3,650 |
| Images after augmentation | 4,949 |
| Training images | 3,899 |
| Validation images | 850 |
| Test images | 200 |
| Number of classes | 6 |
| Annotation format | YOLO bounding boxes |
| Annotation / augmentation platform | Roboflow |

The complete dataset is **not included in this repository** because of its size and source/licensing considerations.

### Dataset Augmentation

The dataset included transformations intended to represent underwater visual variation, including:

- Rotation
- Horizontal flipping
- Random crop / zoom
- Brightness and contrast changes
- Saturation and hue changes
- Noise injection
- Motion blur
- Gaussian blur

---

## Model Comparison

Three YOLOv8 model sizes were evaluated independently.

| Model | Epochs | Final Box Loss | Final Classification Loss | GPU Memory | Weight Size |
|---|---:|---:|---:|---:|---:|
| YOLOv8n | 185 | 0.8448 | 0.7480 | 4.63 GB | 11.7 MB |
| YOLOv8s | 133 | 0.6913 | 0.5725 | 5.32 GB | 42.8 MB |
| YOLOv8m | 50 | 0.8074 | 0.6723 | 6.47 GB | 49.6 MB |

All models used a **640×640 input size**.

The project report describes:

- **YOLOv8n** as lightweight and robust under noisy inputs.
- **YOLOv8s** as a strong balance between accuracy and resource usage.
- **YOLOv8m** as providing stronger certainty for some texture-rich classes while requiring more computation.

---

## Video Detection

The trained models were tested on underwater video containing multiple coral colonies, fish, divers, sediment, and reef structures.

The detector performs **multi-class, instance-aware object detection**, producing separate bounding boxes for individual objects in a frame.

Example applications include:

- Diver-assisted reef surveys
- ROV/AUV monitoring
- Fixed underwater cameras
- Long-term coral health monitoring
- Automated conservation workflows

### Demo

Place the project demo video at:

```text
demo/coral_detection_demo.mp4
```

Recommended GitHub demo format:

- MP4
- H.264
- 1280×720
- 30 FPS
- 10–20 seconds
- Preferably below 30 MB

Run video inference with:

```bash
python src/predict_video.py --source demo/coral_detection_demo.mp4
```

You can adjust the confidence threshold:

```bash
python src/predict_video.py --source demo/coral_detection_demo.mp4 --conf 0.16
```

---

## Robustness Testing

The project also evaluated detection under degraded visual conditions, including stronger:

- Blur
- Grain / noise
- Contrast loss

The report found that the YOLOv8 variants retained the ability to identify coral structures under degraded inputs, although confidence and recall varied between models and classes.

---

## Key Findings

- Multiple coral colonies, fish, and divers could be detected in the same frame.
- Adding Fish and Scuba Diver classes helped reduce confusion between coral and non-coral objects.
- The system maintained detections under several degraded underwater visual conditions.
- **White Pox Disease** was the most challenging class because of limited representation and small, blurred, visually ambiguous lesions.
- Larger models could provide stronger confidence on some difficult visual patterns but require more computational resources.

---

## Training

Install the required packages:

```bash
pip install -r requirements.txt
```

The concise training script is:

```bash
python src/train.py
```

The repository's `train.py` provides a simple YOLOv8m training configuration based on the project experiment. The complete academic report contains the broader comparison between YOLOv8n, YOLOv8s, and YOLOv8m.

### Dataset Configuration

Update:

```text
configs/data.yaml
```

with the location of your local dataset.

Expected YOLO dataset structure:

```text
coral_dataset/
├── images/
│   ├── train/
│   ├── val/
│   └── test/
└── labels/
    ├── train/
    ├── val/
    └── test/
```

---

## Inference

Place your trained model at:

```text
weights/best.pt
```

Then run:

```bash
python src/predict_video.py --source demo/coral_detection_demo.mp4
```

The model will process the video and save the detection output using Ultralytics YOLO.

---

## Repository Structure

```text
coral-reef-yolo-detection/
│
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
│
├── src/
│   ├── train.py
│   └── predict_video.py
│
├── configs/
│   └── data.yaml
│
├── demo/
│   └── coral_detection_demo.mp4
│
├── results/
│   └── evaluation figures
│
└── weights/
    └── best.pt
```

Large datasets and model weights are intentionally excluded from normal Git tracking.

---

## Limitations

The project report identifies several limitations:

- Class imbalance
- Limited examples for rare disease classes
- Small or ambiguous disease lesions
- Underwater blur and turbidity
- False positives in visually complex scenes
- Increased computational requirements for larger models

In particular, **White Pox Disease** requires additional data and further model improvement.

---

## Future Work

Potential improvements identified in the project include:

- Expanding rare disease classes
- Collecting more deep/turbid-water imagery
- Improving detection of small lesions
- Adding temporal tracking such as DeepSORT
- Optimizing models for low-power edge devices
- Deployment on AUVs, ROVs, and underwater drones
- Incorporating environmental parameters such as temperature and pH

---

## Technologies

- Python
- PyTorch
- Ultralytics YOLOv8
- OpenCV
- Roboflow
- CUDA / NVIDIA GPU acceleration

---

## Project Team

**Debargha Sanyal**  
**Sandipan Roy**  
**Nilendu Barman**

Department of Information Technology  
Narula Institute of Technology

---

## Resume Description

> **Real-Time Coral Reef Disease Detection using YOLOv8** — Developed a six-class underwater object detection system for coral health monitoring using YOLOv8n/s/m, trained on 4,949 augmented images with YOLO-format annotations. Evaluated multi-object video detection and robustness under degraded underwater conditions, including blur, noise, and contrast loss.

---

## Academic Report

This repository contains the implementation and demonstration components of the project. The full academic report contains the detailed methodology, experimental discussion, model comparison, and evaluation.

