from PyQt5.QtWidgets import QLabel
from PyQt5.QtGui import QPainter, QPen
from PyQt5.QtCore import Qt, QRect

class ROIWidget(QLabel):
    def __init__(self):
        super().__init__()
        self.start = None
        self.end = None
        self.roi_rect = None

    def mousePressEvent(self, event):
        self.start = event.pos()
        self.end = event.pos()
        self.update()

    def mouseMoveEvent(self, event):
        self.end = event.pos()
        self.update()

    def mouseReleaseEvent(self, event):
        self.roi_rect = QRect(self.start, self.end)
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        if self.start and self.end:
            painter = QPainter(self)
            painter.setPen(QPen(Qt.red, 2))
            painter.drawRect(QRect(self.start, self.end)) #ROI 鼠标框选代码#
