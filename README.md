# MiBoD — Blood cell detection

Automated detection of white blood cells, red blood cells and platelets in blood smear microscopy images with YOLO11l.

![Validation predictions](runs/detect/train2/val_batch0_pred.jpg)

## Overview

| | |
|---|---|
| Task | Object detection — `WBC`, `RBC`, `Platelets` |
| Model | YOLO11l (Ultralytics) |
| Input size | 640 × 640 |
| Training | 120 epochs, batch 16 |

Validation metrics (`runs/detect/train2`):

| Precision | Recall | mAP@50 | mAP@50-95 |
|:---------:|:------:|:------:|:---------:|
| 0.989 | 0.986 | 0.994 | 0.850 |

![Training curves](runs/detect/train2/results.png)

![Confusion matrix](runs/detect/train2/confusion_matrix.png)

## Usage

```bash
pip install ultralytics

# Convert Pascal VOC XML annotations to YOLO .txt labels
python xmltoyolo.py

# Train
python training.py
```

> `data.yml` and the paths inside `xmltoyolo.py` point to a local dataset (`/home/whif/Data/...`). Update them before running.

## Files

- `xmltoyolo.py` — Pascal VOC XML → YOLO label converter
- `training.py` — YOLO11l training script
- `data.yml` — dataset config
- `runs/` — training runs (curves, confusion matrices, batch previews)
