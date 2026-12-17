
import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon
from PySide6.QtCore import (
    QPropertyAnimation,
    QEasingCurve
)

from ui.main_window import MainWindow
from ui.splash_screen import SplashScreen


def main():

    app = QApplication(sys.argv)

    app.setApplicationName("SPECTRE-6")
    app.setApplicationVersion("1.2.0")
    app.setStyle("Fusion")

    app.setQuitOnLastWindowClosed(False)

    base_directory = Path(__file__).resolve().parent

    # Application icon
    logo_path = (
        base_directory / "assets" / "logo.png"
    )

    if logo_path.exists():

        app.setWindowIcon(
            QIcon(str(logo_path))
        )

    # Load stylesheet
    stylesheet = (
        base_directory / "ui" / "styles.qss"
    )

    if stylesheet.exists():

        app.setStyleSheet(
            stylesheet.read_text(encoding="utf-8")
        )

    # Prepare main window
    window = MainWindow()

    window.setWindowOpacity(0.0)

    # Create startup screen
    splash = SplashScreen()

    def launch_window():

        window.show()

        splash.close()

        app.setQuitOnLastWindowClosed(True)

        window.entrance_animation = (
            QPropertyAnimation(
                window,
                b"windowOpacity",
                window
            )
        )

        window.entrance_animation.setDuration(450)

        window.entrance_animation.setStartValue(0.0)
        window.entrance_animation.setEndValue(1.0)

        window.entrance_animation.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

        window.entrance_animation.start()

    splash.finished.connect(launch_window)

    splash.start()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
