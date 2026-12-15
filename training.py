from ultralytics import YOLO

model = YOLO("yolo11l.pt")

results = model.train(data="data.yml", epochs=120, imgsz=640)
