from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QFrame,
)

from arceion.qt.contrib.widgets.SkeletonSet.Skeleton import Skeleton
from arceion.qt.util import UI


class SkeletonCard(QFrame):

    def __init__(self, parent=None):
        super().__init__(parent)
        self._width = 350
        self._height = 160
        self._radius = 16
        self.setFixedSize(UI.dp(self._width), UI.dp(self._height))
        self.setStyleSheet("""
        QFrame {
            background-color: #E5E7EB;
            border: 0px solid transparent;
            border-radius: 16px;
        }
        """)

        self.setFixedWidth(UI.dp(280))

    def setSkeletonSize(self, width: int, height: int):
        self._width = width
        self._height = height
        self.setFixedSize(UI.dp(width), UI.dp(height))

    def setRadius(self, radius: int):
        self._radius = radius
        self.setStyleSheet(f"""
        QFrame {{
            background-color: #E5E7EB;
            border: 0px solid transparent;
            border-radius: {radius}px;
        }}
        """)

        self.setStyleSheet("""
                QFrame {
            background: white;
            border: 1px solid #E5E7EB;
            border-radius: 12px;
        }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(
            UI.dp(16),
            UI.dp(16),
            UI.dp(16),
            UI.dp(16),
        )
        layout.setSpacing(UI.dp(10))
        # title
        layout.addWidget(Skeleton(width=160, height=14))

        # subtitle
        layout.addWidget(Skeleton(width=120, height=14))

        layout.addSpacing(UI.dp(6))

        # image
        layout.addWidget(
            Skeleton(
                width=248,
                height=140,
                radius=8,
            )
        )