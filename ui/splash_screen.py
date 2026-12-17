
from pathlib import Path

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QProgressBar
)

from PySide6.QtCore import (
    Qt,
    QPropertyAnimation,
    QEasingCurve,
    QTimer,
    Signal
)

from PySide6.QtGui import QPixmap


class SplashScreen(QWidget):

    finished = Signal()

    def __init__(self):
        super().__init__()

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.SplashScreen
        )

        self.setFixedSize(580, 460)
        self.setWindowOpacity(0.0)

        self.setStyleSheet("""
            QWidget {
                background-color: #0B1014;
                color: #B5C8A3;
                font-family: "Segoe UI";
            }

            QProgressBar {
                background-color: #25332A;
                border: none;
                border-radius: 2px;
                height: 4px;
            }

            QProgressBar::chunk {
                background-color: #A9BC92;
                border-radius: 2px;
            }
        """)

        layout = QVBoxLayout(self)

        layout.setContentsMargins(
            65, 30, 65, 35
        )

        layout.setSpacing(12)
        layout.addStretch()

        # Logo
        logo_path = (
            Path(__file__).resolve().parent.parent
            / "assets"
            / "logo.png"
        )

        logo = QLabel()
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        pixmap = QPixmap(str(logo_path))

        if not pixmap.isNull():

            logo.setPixmap(
                pixmap.scaled(
                    220,
                    220,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

        layout.addWidget(logo)

        # Title
        title = QLabel("S P E C T R E - 6")

        title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        title.setStyleSheet("""
            font-size: 29px;
            font-weight: 800;
            color: #C5D6B5;
        """)

        layout.addWidget(title)

        subtitle = QLabel(
            "DEFENSIVE COMMUNICATIONS UNIT"
        )

        subtitle.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        subtitle.setStyleSheet("""
            font-size: 11px;
            letter-spacing: 2px;
            color: #84918A;
        """)

        layout.addWidget(subtitle)
        layout.addStretch()

        # Loading indicator
        self.progress = QProgressBar()

        self.progress.setRange(0, 100)
        self.progress.setTextVisible(False)
        self.progress.setFixedHeight(4)

        layout.addWidget(self.progress)

        self.status = QLabel("STARTING APPLICATION")

        self.status.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.status.setStyleSheet("""
            font-family: "Consolas";
            font-size: 11px;
            color: #84918A;
        """)

        layout.addWidget(self.status)

        version = QLabel("SPC-06  /  VERSION 1.2.0")

        version.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        version.setStyleSheet("""
            font-size: 10px;
            color: #56635D;
        """)

        layout.addWidget(version)

        # Fade-in animation
        self.fade = QPropertyAnimation(
            self, b"windowOpacity", self
        )

        self.fade.setDuration(500)
        self.fade.setStartValue(0.0)
        self.fade.setEndValue(1.0)

        self.fade.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

        # Progress animation
        self.loading = QPropertyAnimation(
            self.progress, b"value", self
        )

        self.loading.setDuration(1800)
        self.loading.setStartValue(0)
        self.loading.setEndValue(100)

        self.loading.setEasingCurve(
            QEasingCurve.Type.InOutCubic
        )

        self.loading.finished.connect(
            self.complete
        )

    def start(self):

        self.show()

        self.fade.start()
        self.loading.start()

        QTimer.singleShot(
            800,
            lambda: self.status.setText(
                "PREPARING WORKSPACE"
            )
        )

    def complete(self):

        self.status.setText("OPENING SPECTRE-6")

        QTimer.singleShot(
            250, self.finished.emit
        )
