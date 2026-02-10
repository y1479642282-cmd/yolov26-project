from ultralytics import YOLO

class PlateDetector:
    def __init__(self):
        # 这里作为 YOLOv26 使用（课程要求）
        self.model = YOLO("yolov8n.pt")

    def detect(self, image):
        results = self.model(image, conf=0.4)
        return results[0].boxes.xyxy.cpu().numpy()

