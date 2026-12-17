
from pathlib import Path

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QLabel, QPushButton,
    QTextEdit, QLineEdit, QFrame,
    QApplication, QFileDialog, QMessageBox
)

from PySide6.QtCore import Qt

from PySide6.QtGui import (
    QPixmap, QIcon,
    QShortcut, QKeySequence
)

from core.encryption import EncryptionEngine
from ui.animations import AnimatedButton, fade_in


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.engine = EncryptionEngine()
        self.mode = "encrypt"

        self.setWindowTitle(
            "SPECTRE-6 | Defensive Communications System"
        )

        self.resize(1280, 850)
        self.setMinimumSize(1000, 720)

        self.logo_path = (
            Path(__file__).resolve().parent.parent
            / "assets"
            / "logo.png"
        )

        if self.logo_path.exists():
            self.setWindowIcon(
                QIcon(str(self.logo_path))
            )

        self.build_interface()
        self.setup_shortcuts()

    # ==========================================
    # MAIN LAYOUT
    # ==========================================

    def build_interface(self):

        central = QWidget()
        self.setCentralWidget(central)

        layout = QHBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        layout.addWidget(self.create_sidebar())
        layout.addWidget(self.create_workspace(), 1)

    def make_label(self, text, name):

        label = QLabel(text)
        label.setObjectName(name)

        return label

    def separator(self):

        line = QFrame()
        line.setObjectName("separator")
        line.setFixedHeight(1)

        return line

    # ==========================================
    # SIDEBAR
    # ==========================================

    def create_sidebar(self):

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(250)

        layout = QVBoxLayout(sidebar)

        layout.setContentsMargins(
            22, 25, 22, 22
        )

        layout.setSpacing(12)

        logo = QLabel()
        logo.setObjectName("brandLogo")

        logo.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        pixmap = QPixmap(str(self.logo_path))

        if not pixmap.isNull():

            logo.setPixmap(
                pixmap.scaled(
                    190, 190,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )

        else:

            logo.setText("SPECTRE-6")
            logo.setObjectName("logo")

        layout.addWidget(logo)

        subtitle = self.make_label(
            "DEFENSIVE COMMUNICATIONS UNIT",
            "subtitle"
        )

        subtitle.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        subtitle.setWordWrap(True)

        layout.addWidget(subtitle)
        layout.addSpacing(12)
        layout.addWidget(self.separator())
        layout.addSpacing(10)

        layout.addWidget(
            self.make_label(
                "OPERATIONS", "sectionLabel"
            )
        )

        self.encrypt_nav = QPushButton(
            "01     Encrypt"
        )

        self.decrypt_nav = QPushButton(
            "02     Decrypt"
        )

        for button in (
            self.encrypt_nav,
            self.decrypt_nav
        ):

            button.setObjectName("navButton")
            button.setCheckable(True)

            button.setCursor(
                Qt.CursorShape.PointingHandCursor
            )

        self.encrypt_nav.setChecked(True)

        self.encrypt_nav.clicked.connect(
            lambda: self.change_mode("encrypt")
        )

        self.decrypt_nav.clicked.connect(
            lambda: self.change_mode("decrypt")
        )

        layout.addWidget(self.encrypt_nav)
        layout.addWidget(self.decrypt_nav)

        info_button = QPushButton(
            "03     System information"
        )

        info_button.setObjectName("navButton")

        info_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        info_button.clicked.connect(
            self.show_system_info
        )

        layout.addWidget(info_button)
        layout.addStretch()

        # System information card
        system_card = QFrame()
        system_card.setObjectName("systemCard")

        card_layout = QVBoxLayout(system_card)
        card_layout.setContentsMargins(
            14, 14, 14, 14
        )

        card_layout.setSpacing(10)

        card_layout.addWidget(
            self.make_label(
                "SYSTEM STATUS", "sectionLabel"
            )
        )

        card_layout.addWidget(
            self.make_label(
                "●  Operational", "onlineStatus"
            )
        )

        card_layout.addWidget(self.separator())

        for text in (
            "DESIGNATION  SPC-06",
            "PROTOCOL     FERNET",
            "NETWORK      OFFLINE"
        ):

            card_layout.addWidget(
                self.make_label(
                    text, "systemInfo"
                )
            )

        layout.addWidget(system_card)
        layout.addSpacing(10)

        layout.addWidget(
            self.make_label(
                "BUILD 1.2.0  /  LOCAL MODE",
                "subtitle"
            )
        )

        return sidebar

    # ==========================================
    # WORKSPACE
    # ==========================================

    def create_workspace(self):

        workspace = QWidget()
        workspace.setObjectName("workspace")

        layout = QVBoxLayout(workspace)

        layout.setContentsMargins(
            38, 25, 38, 22
        )

        layout.setSpacing(14)

        # Top header
        header = QHBoxLayout()

        self.operation_label = self.make_label(
            "OPERATIONS / 01",
            "sectionLabel"
        )

        header.addWidget(self.operation_label)
        header.addStretch()

        header.addWidget(
            self.make_label(
                "●  SYSTEM READY",
                "onlineStatus"
            )
        )

        layout.addLayout(header)
        layout.addWidget(self.separator())

        # Title
        self.page_title = self.make_label(
            "Message encryption",
            "pageTitle"
        )

        self.description = self.make_label(
            "Protect sensitive information with "
            "authenticated encryption.",
            "description"
        )

        self.description.setWordWrap(True)

        layout.addWidget(self.page_title)
        layout.addWidget(self.description)

        # Message input card
        input_card = QFrame()
        input_card.setObjectName("panel")

        input_layout = QVBoxLayout(input_card)

        input_layout.setContentsMargins(
            18, 15, 18, 12
        )

        self.input_label = self.make_label(
            "01 / PLAINTEXT INPUT",
            "sectionLabel"
        )

        input_layout.addWidget(self.input_label)

        self.input_text = QTextEdit()

        self.input_text.setAcceptRichText(False)

        self.input_text.setPlaceholderText(
            "Enter your message..."
        )

        self.input_text.textChanged.connect(
            self.update_character_count
        )

        input_layout.addWidget(self.input_text, 1)

        self.character_count = self.make_label(
            "0 CHARACTERS",
            "subtitle"
        )

        input_layout.addWidget(
            self.character_count
        )

        layout.addWidget(input_card, 1)

        # Key card
        key_card = QFrame()
        key_card.setObjectName("panel")

        key_layout = QVBoxLayout(key_card)

        key_layout.setContentsMargins(
            18, 14, 18, 14
        )

        key_header = QHBoxLayout()

        key_header.addWidget(
            self.make_label(
                "02 / ENCRYPTION KEY",
                "sectionLabel"
            )
        )

        key_header.addStretch()

        generate = AnimatedButton(
            "+ Generate key"
        )

        generate.clicked.connect(
            self.generate_key
        )

        key_header.addWidget(generate)

        key_layout.addLayout(key_header)

        key_row = QHBoxLayout()

        self.key_input = QLineEdit()

        self.key_input.setPlaceholderText(
            "Generate or enter your key"
        )

        self.key_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.show_key_button = AnimatedButton(
            "Show"
        )

        self.show_key_button.clicked.connect(
            self.toggle_key
        )

        copy_key = AnimatedButton("Copy")

        copy_key.clicked.connect(
            self.copy_key
        )

        key_row.addWidget(self.key_input, 1)
        key_row.addWidget(self.show_key_button)
        key_row.addWidget(copy_key)

        key_layout.addLayout(key_row)

        layout.addWidget(key_card)

        # Primary action
        self.action_button = AnimatedButton(
            "ENCRYPT MESSAGE",
            primary=True
        )

        self.action_button.setMinimumHeight(48)

        self.action_button.clicked.connect(
            self.process_message
        )

        layout.addWidget(self.action_button)

        # Output card
        output_card = QFrame()
        output_card.setObjectName("panel")

        output_layout = QVBoxLayout(output_card)

        output_layout.setContentsMargins(
            18, 14, 18, 14
        )

        output_header = QHBoxLayout()

        self.output_label = self.make_label(
            "03 / ENCRYPTED OUTPUT",
            "sectionLabel"
        )

        output_header.addWidget(self.output_label)
        output_header.addStretch()

        for text, action in (
            ("Copy", self.copy_output),
            ("Export", self.export_output),
            ("Clear", self.clear_workspace)
        ):

            button = AnimatedButton(text)
            button.clicked.connect(action)

            output_header.addWidget(button)

        output_layout.addLayout(output_header)

        self.output_text = QTextEdit()

        self.output_text.setReadOnly(True)

        self.output_text.setPlaceholderText(
            "Awaiting encryption..."
        )

        output_layout.addWidget(
            self.output_text, 1
        )

        layout.addWidget(output_card, 1)

        # Footer
        layout.addWidget(self.separator())

        footer = QHBoxLayout()

        footer.addWidget(
            self.make_label(
                "FERNET / AUTHENTICATED ENCRYPTION",
                "subtitle"
            )
        )

        footer.addStretch()

        self.status_label = self.make_label(
            "System initialized",
            "onlineStatus"
        )

        footer.addWidget(self.status_label)

        layout.addLayout(footer)

        return workspace

    # ==========================================
    # ANIMATED STATUS
    # ==========================================

    def notify(self, message, error=False):

        self.status_label.setText(message)

        color = (
            "#E49B91" if error else "#B5C8A3"
        )

        self.status_label.setStyleSheet(
            f"color: {color};"
            "font-size: 11px;"
            "font-weight: 600;"
        )

        fade_in(
            self.status_label,
            duration=350,
            start=0.2
        )

    # ==========================================
    # MODE SWITCHING
    # ==========================================

    def change_mode(self, mode):

        self.encrypt_nav.setChecked(
            mode == "encrypt"
        )

        self.decrypt_nav.setChecked(
            mode == "decrypt"
        )

        if mode == self.mode:
            return

        self.mode = mode

        self.input_text.clear()
        self.output_text.clear()

        if mode == "encrypt":

            self.operation_label.setText(
                "OPERATIONS / 01"
            )

            self.page_title.setText(
                "Message encryption"
            )

            self.description.setText(
                "Protect sensitive information with "
                "authenticated encryption."
            )

            self.input_label.setText(
                "01 / PLAINTEXT INPUT"
            )

            self.output_label.setText(
                "03 / ENCRYPTED OUTPUT"
            )

            self.action_button.setText(
                "ENCRYPT MESSAGE"
            )

            self.input_text.setPlaceholderText(
                "Enter your message..."
            )

            self.output_text.setPlaceholderText(
                "Awaiting encryption..."
            )

        else:

            self.operation_label.setText(
                "OPERATIONS / 02"
            )

            self.page_title.setText(
                "Message decryption"
            )

            self.description.setText(
                "Recover encrypted information using "
                "the original encryption key."
            )

            self.input_label.setText(
                "01 / ENCRYPTED INPUT"
            )

            self.output_label.setText(
                "03 / DECRYPTED OUTPUT"
            )

            self.action_button.setText(
                "DECRYPT MESSAGE"
            )

            self.input_text.setPlaceholderText(
                "Enter encrypted message..."
            )

            self.output_text.setPlaceholderText(
                "Awaiting decryption..."
            )

        fade_in(self.page_title, 250)
        fade_in(self.description, 300)
        fade_in(self.input_text, 250, 0.5)
        fade_in(self.output_text, 250, 0.5)

        self.notify("Workspace ready")

    # ==========================================
    # KEY MANAGEMENT
    # ==========================================

    def generate_key(self):

        if self.key_input.text():

            answer = QMessageBox.question(
                self,
                "Replace key?",
                "Save your existing key before "
                "generating a new one.\n\n"
                "Replace the current key?",
                QMessageBox.StandardButton.Yes
                | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )

            if answer != QMessageBox.StandardButton.Yes:
                return

        self.key_input.setText(
            self.engine.generate_key()
        )

        self.key_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.show_key_button.setText("Show")

        fade_in(self.key_input, 300, 0.4)

        self.notify("New encryption key generated")

    def toggle_key(self):

        hidden = (
            self.key_input.echoMode()
            == QLineEdit.EchoMode.Password
        )

        self.key_input.setEchoMode(
            QLineEdit.EchoMode.Normal
            if hidden
            else QLineEdit.EchoMode.Password
        )

        self.show_key_button.setText(
            "Hide" if hidden else "Show"
        )

    # ==========================================
    # CRYPTOGRAPHIC OPERATIONS
    # ==========================================

    def process_message(self):

        message = self.input_text.toPlainText()
        key = self.key_input.text()

        self.output_text.clear()

        try:

            if self.mode == "encrypt":

                result = self.engine.encrypt(
                    message, key
                )

                status = "Encryption successful"

            else:

                result = self.engine.decrypt(
                    message, key
                )

                status = "Decryption successful"

            self.output_text.setPlainText(result)

            fade_in(
                self.output_text,
                duration=400,
                start=0.15
            )

            self.notify(status)

        except ValueError as error:

            self.notify(
                "Operation failed",
                error=True
            )

            QMessageBox.warning(
                self,
                "SPECTRE-6 | Operation failed",
                str(error)
            )

    def update_character_count(self):

        count = len(
            self.input_text.toPlainText()
        )

        self.character_count.setText(
            f"{count:,} CHARACTERS"
        )

    # ==========================================
    # CLIPBOARD
    # ==========================================

    def copy_key(self):

        if self.key_input.text():

            QApplication.clipboard().setText(
                self.key_input.text()
            )

            self.notify("Key copied to clipboard")

    def copy_output(self):

        output = self.output_text.toPlainText()

        if output:

            QApplication.clipboard().setText(output)

            self.notify("Output copied")

    # ==========================================
    # EXPORT
    # ==========================================

    def export_output(self):

        output = self.output_text.toPlainText()

        if not output:

            self.notify(
                "No output available",
                error=True
            )

            return

        default_name = (
            "spectre_encrypted.txt"
            if self.mode == "encrypt"
            else "spectre_decrypted.txt"
        )

        if self.mode == "decrypt":

            answer = QMessageBox.question(
                self,
                "Export plaintext?",
                "The exported file will contain "
                "unencrypted information.",
                QMessageBox.StandardButton.Yes
                | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )

            if answer != QMessageBox.StandardButton.Yes:
                return

        filename, _ = QFileDialog.getSaveFileName(
            self,
            "Export message",
            default_name,
            "Text Files (*.txt)"
        )

        if filename:

            try:

                Path(filename).write_text(
                    output,
                    encoding="utf-8"
                )

                self.notify("Message exported")

            except OSError as error:

                self.notify(
                    "Export failed",
                    error=True
                )

                QMessageBox.warning(
                    self,
                    "Export failed",
                    str(error)
                )

    # ==========================================
    # CLEAR WORKSPACE
    # ==========================================

    def clear_workspace(self):

        answer = QMessageBox.question(
            self,
            "Clear workspace?",
            "All messages and the current key "
            "will be cleared from the interface.\n\n"
            "Continue?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        self.input_text.clear()
        self.output_text.clear()
        self.key_input.clear()

        self.key_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.show_key_button.setText("Show")

        self.notify("Workspace cleared")

    # ==========================================
    # SYSTEM INFORMATION
    # ==========================================

    def show_system_info(self):

        QMessageBox.information(
            self,
            "SPECTRE-6 | System Information",
            "SPECTRE-6\n"
            "Defensive Communications System\n\n"
            "Version: 1.2.0\n"
            "Designation: SPC-06\n"
            "Framework: Python / PySide6\n"
            "Encryption: Fernet\n"
            "Cipher: AES-128-CBC\n"
            "Authentication: HMAC-SHA256\n"
            "Network: Offline\n\n"
            "Educational cryptography project."
        )

    # ==========================================
    # KEYBOARD SHORTCUTS
    # ==========================================

    def setup_shortcuts(self):

        shortcuts = (
            ("Ctrl+Return", self.process_message),
            ("Ctrl+G", self.generate_key),
            ("Ctrl+S", self.export_output),
            ("Ctrl+1", lambda: self.change_mode("encrypt")),
            ("Ctrl+2", lambda: self.change_mode("decrypt")),
            ("Ctrl+Shift+X", self.clear_workspace)
        )

        self.shortcuts = []

        for sequence, action in shortcuts:

            shortcut = QShortcut(
                QKeySequence(sequence), self
            )

            shortcut.activated.connect(action)

            self.shortcuts.append(shortcut)
