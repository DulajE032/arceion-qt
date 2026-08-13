from PyQt6.QtWidgets import QPushButton

from arceion.qt.contrib.styles.Toggle import defaultToggle
from arceion.qt.util import Style, UI

__all__ = ["Toggle"]


class Toggle(QPushButton):

    _style: Style = defaultToggle

    def __init__(
        self,
        parent=None,
        text: str = "",
        checked: bool = False,
        radius: int = 8,
        padding: int = 8,
    ):
        super().__init__(text, parent)

        self._radius = radius
        self._padding = padding

        self.setCheckable(True)
        self.setChecked(checked)

        self.updateStyle()

    def setStyle(self, style: Style):
        self._style = style
        self.updateStyle()

    def updateStyle(self):
        self._style.update(
            borderRadius=UI.dp(self._radius),
            padding=UI.dp(self._padding),
        ).apply(self)