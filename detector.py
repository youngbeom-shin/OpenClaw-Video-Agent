from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect_person(frame_path):
    results = model(frame_path)
    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            if cls == 0:
                return True
    return False
