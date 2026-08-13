from PyQt6.QtWidgets import QWidget, QVBoxLayout

from arceion.qt.contrib.widgets.SkeletonSet.Skeleton import Skeleton
from arceion.qt.util import UI

__all__ = ["SkeletonText"]


class SkeletonText(QWidget):

    def __init__(
        self,
        parent=None,
        lines: int = 3,
        width: int = 240,
        height: int = 16,
    ):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(UI.dp(8))

        for i in range(lines):
            currentWidth = width if i < lines - 1 else int(width * 0.75)

            layout.addWidget(
                Skeleton(
                    width=currentWidth,
                    height=height,
                )
            )