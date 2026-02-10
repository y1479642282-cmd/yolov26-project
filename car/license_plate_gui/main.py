import sys
import cv2
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QFileDialog
from PyQt5.QtGui import QPixmap, QImage
from roi_widget import ROIWidget
from detector import PlateDetector

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("YOLOv26 ROI 车牌定位系统")
        self.resize(800, 600)

        self.image = None
        self.detector = PlateDetector()

        self.label = ROIWidget()

        self.btn_load = QPushButton("Upload Image")
        self.btn_load.clicked.connect(self.load_image)

        self.btn_detect = QPushButton("ROI in-area detection")
        self.btn_detect.clicked.connect(self.detect)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.btn_load)
        layout.addWidget(self.btn_detect)
        self.setLayout(layout)

    def load_image(self):
        file, _ = QFileDialog.getOpenFileName(self, "选择图片", "", "Images (*.png *.jpg)")
        if file:
            self.image = cv2.imread(file)
            self.show_image(self.image)

    def show_image(self, img):
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        h, w, _ = rgb.shape
        qimg = QImage(rgb.data, w, h, 3*w, QImage.Format_RGB888)
        self.label.setPixmap(QPixmap.fromImage(qimg))

    def detect(self):
        if self.image is None or self.label.roi_rect is None:
            return

        r = self.label.roi_rect
        x1, y1, x2, y2 = r.left(), r.top(), r.right(), r.bottom()
        roi = self.image[y1:y2, x1:x2]

        boxes = self.detector.detect(roi)

        for box in boxes:
            bx1, by1, bx2, by2 = map(int, box)
            cv2.rectangle(self.image, (x1+bx1, y1+by1), (x1+bx2, y1+by2), (0,255,0), 2)

        self.show_image(self.image)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())
