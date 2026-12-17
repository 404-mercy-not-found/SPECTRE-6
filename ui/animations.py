
from PySide6.QtCore import (
    QPropertyAnimation,
    QEasingCurve,
    Property,
    Qt
)

from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QPushButton,
    QGraphicsOpacityEffect
)


def fade_in(widget, duration=350, start=0.0):

    previous = getattr(widget, "_fade_animation", None)

    if previous is not None:
        previous.stop()

    effect = QGraphicsOpacityEffect(widget)
    widget.setGraphicsEffect(effect)

    animation = QPropertyAnimation(
        effect, b"opacity", widget
    )

    animation.setDuration(duration)
    animation.setStartValue(start)
    animation.setEndValue(1.0)

    animation.setEasingCurve(
        QEasingCurve.Type.OutCubic
    )

    widget._fade_animation = animation

    animation.start()


class AnimatedButton(QPushButton):

    def __init__(self, text="", primary=False, parent=None):
        super().__init__(text, parent)

        self.primary = primary

        self.normal_color = QColor(
            "#A9BC92" if primary else "#192128"
        )

        self.hover_color = QColor(
            "#D0DFBE" if primary else "#2B3932"
        )

        self.pressed_color = QColor(
            "#879D71" if primary else "#354638"
        )

        self._color = self.normal_color

        self.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.animation = QPropertyAnimation(
            self, b"backgroundColor", self
        )

        self.animation.setDuration(180)

        self.animation.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

        self.update_style()

    def get_color(self):
        return self._color

    def set_color(self, color):

        self._color = color
        self.update_style()

    backgroundColor = Property(
        QColor, get_color, set_color
    )

    def update_style(self):

        text_color = (
            "#101710" if self.primary else "#D5DDD5"
        )

        border_color = (
            self._color.name()
            if self.primary else "#354139"
        )

        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {self._color.name()};
                color: {text_color};
                border: 1px solid {border_color};
                border-radius: 8px;
                padding: 10px 16px;
                font-weight: 600;
            }}
        """)

    def animate_to(self, color):

        self.animation.stop()

        self.animation.setStartValue(
            self._color
        )

        self.animation.setEndValue(color)

        self.animation.start()

    def enterEvent(self, event):

        self.animate_to(self.hover_color)
        super().enterEvent(event)

    def leaveEvent(self, event):

        self.animate_to(self.normal_color)
        super().leaveEvent(event)

    def mousePressEvent(self, event):

        self.animate_to(self.pressed_color)
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event):

        self.animate_to(
            self.hover_color
            if self.underMouse()
            else self.normal_color
        )

        super().mouseReleaseEvent(event)
