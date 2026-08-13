from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QPushButton, QWidget
from PyQt6.QtGui import QIcon

__all__ = ["ThemeToggle"]


class ThemeToggle(QPushButton):
    """
    ThemeToggle(parent: QWidget | None = None, light_theme: str = "light", dark_theme: str = "synthwave")

    A checkable button component that toggles between two visual states and themes,
    representing a sun (light mode) and a moon (dark/synthwave mode).

    This class serves as the PyQt6 equivalent of a web-based checkbox theme controller.
    It manages its own icon state and emits a signal containing the name of the 
    selected theme whenever it is toggled.

    Attributes:
        themeChanged (pyqtSignal): Signal emitted when the toggle is clicked. 
            Emits a string containing the active theme's name.
    """

    themeChanged: pyqtSignal = pyqtSignal(str)

    def __init__(
        self,
        parent: QWidget | None = None,
        light_theme: str = "light",
        dark_theme: str = "synthwave",
    ):
        """
        Initializes the ThemeToggle component with specified theme strings and icons.

        Args:
            parent (QWidget | None): The parent widget reference. Defaults to None.
            light_theme (str): The string identifier for the unchecked (sun) state.
            dark_theme (str): The string identifier for the checked (moon) state.
        """
        super().__init__(parent)

        self.light_theme = light_theme
        self.dark_theme = dark_theme

        # Make the button act like a checkbox (stays pressed when clicked)
        self.setCheckable(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        # Remove standard button borders so it looks like a pure icon
        self.setStyleSheet("""
            QPushButton {
                border: none;
                background: transparent;
            }
            QPushButton:hover {
                background: rgba(128, 128, 128, 0.1);
                border-radius: 4px;
            }
        """)

        
        self.sun_icon = QIcon("assets/icons/dark.svg")  # Path to your sun icon
        self.moon_icon = QIcon("assets/icons/light.svg")  # Path to your moon icon

        # Set the initial state (Unchecked = Sun)
        self.setIcon(self.sun_icon)
        
        # Connect the built-in toggled signal to our custom handler
        self.toggled.connect(self._on_toggled)

    def _on_toggled(self, checked: bool) -> None:
        """
        Internal slot handler for the toggled event. Swaps the icon and emits
        the themeChanged signal.

        Args:
            checked (bool): The new checked state of the button.
        """
        if checked:
            # Switch to Moon / Synthwave
            self.setIcon(self.moon_icon)
            self.themeChanged.emit(self.dark_theme)
        else:
            # Switch to Sun / Light
            self.setIcon(self.sun_icon)
            self.themeChanged.emit(self.light_theme)

    def set_theme_state(self, is_dark: bool) -> None:
        """
        Programmatically sets the toggle state without requiring a user click.
        
        Args:
            is_dark (bool): True to activate the dark theme, False for light theme.
        """
        self.setChecked(is_dark)