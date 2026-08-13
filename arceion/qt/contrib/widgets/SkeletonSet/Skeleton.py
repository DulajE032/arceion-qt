from PyQt6.QtCore import (
    QEasingCurve,
    QPropertyAnimation,
    QSequentialAnimationGroup,
)
from PyQt6.QtWidgets import (
    QFrame,
    QGraphicsOpacityEffect,
)

from arceion.qt.contrib.styles.Skeleton import defaultSkeleton
from arceion.qt.util import UI, Style


class Skeleton(QFrame):

    _style: Style = defaultSkeleton

    def __init__(
        self,
        parent=None,
        width: int = 100,
        height: int = 16,
        radius: int = 8,
    ):
        super().__init__(parent)

        self._width = width
        self._height = height
        self._radius = radius

        self.setFixedSize(UI.dp(width), UI.dp(height))

        self.updateStyle()

        self._effect = QGraphicsOpacityEffect(self)
        self.setGraphicsEffect(self._effect)

        fadeIn = QPropertyAnimation(self._effect, b"opacity")
        fadeIn.setDuration(700)
        fadeIn.setStartValue(0.45)
        fadeIn.setEndValue(1.0)
        fadeIn.setEasingCurve(QEasingCurve.Type.InOutSine)

        fadeOut = QPropertyAnimation(self._effect, b"opacity")
        fadeOut.setDuration(700)
        fadeOut.setStartValue(1.0)
        fadeOut.setEndValue(0.45)
        fadeOut.setEasingCurve(QEasingCurve.Type.InOutSine)

        self._animation = QSequentialAnimationGroup(self)
        self._animation.addAnimation(fadeIn)
        self._animation.addAnimation(fadeOut)
        self._animation.setLoopCount(-1)

        self._animation.start()

    def setStyle(self, style: Style):
        self._style = style
        self.updateStyle()

    def setRadius(self, radius: int):
        self._radius = radius
        self.updateStyle()

    def setSkeletonSize(self, width: int, height: int):
        self._width = width
        self._height = height

        self.setFixedSize(UI.dp(width), UI.dp(height))
        self.updateStyle()

    def updateStyle(self):
        self._style.update(
            borderRadius=UI.dp(self._radius),
        ).apply(self)

