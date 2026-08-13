from arceion.qt.contrib.enums import BorderStyle
from arceion.qt.contrib.widgets.Attr import Border
from arceion.qt.util import Style

__all__ = ["defaultSkeleton", "skeletonText", "skeletonCard"]

defaultSkeleton = Style(
    """
QFrame [
    background-color: {backgroundColor};
    border: {border};
    border-radius: {borderRadius}px;
    min-height: {height}px;
    min-width: {width}px;
]
""",
    **dict(
        backgroundColor="#E5E7EB",
        border=Border(BorderStyle.NONE).qss,
        borderRadius=8,
        height=16,
        width=200,
    ),
)

skeletonText = defaultSkeleton.update(
    backgroundColor="#E5E7EB",
    borderRadius=6,
    height=14,
    width=260,
)

skeletonCard = defaultSkeleton.update(
    backgroundColor="#E5E7EB",
    borderRadius=16,
    height=160,
    width=420,
)