from arceion.qt.util import Style

__all__ = ["defaultToggle"]

defaultToggle = Style("""
QPushButton {{
    background-color: transparent;
    border: 1px solid #D1D5DB;
    border-radius: {borderRadius}px;
    padding: {padding}px;
    color: #111827;
}}

QPushButton:hover {{
    background-color: #F3F4F6;
}}

QPushButton:checked {{
    background-color: #111827;
    color: white;
}}

QPushButton:disabled {{
    background-color: #F9FAFB;
    color: #9CA3AF;
}}
""")