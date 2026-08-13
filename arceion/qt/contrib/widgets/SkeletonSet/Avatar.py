from PyQt6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout
from arceion.qt.contrib.widgets.SkeletonSet.Skeleton import Skeleton

class SkeletonAvatar(QWidget):
    def __init__(self, parent=None, size=40):
        super().__init__(parent)

        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(16)

        # avatar circle
        self.avatar = Skeleton(self, width=size, height=size, radius=size // 2)
        self.avatar.setFixedSize(size, size)  # must be same width/height
        self.avatar.setStyleSheet(f"""
            QFrame {{
                background-color: #E5E7EB;
                border-radius: {size // 2}px;
            }}
        """)

        textLayout = QVBoxLayout()
        textLayout.setContentsMargins(0, 0, 0, 0)
        textLayout.setSpacing(8)

        self.line1 = Skeleton(self, width=150, height=16, radius=6)
        self.line2 = Skeleton(self, width=100, height=16, radius=6)

        textLayout.addWidget(self.line1)
        textLayout.addWidget(self.line2)

        root.addWidget(self.avatar)
        root.addLayout(textLayout)