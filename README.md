
<div align="center">

<img src="assets/logo.png" width="220" alt="SPECTRE-6 Emblem">

# S P E C T R E - 6

### DEFENSIVE COMMUNICATIONS UNIT

*Privacy. Integrity. Confidentiality.*

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PySide6](https://img.shields.io/badge/PySide6-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-0078D6?style=for-the-badge)
![Version](https://img.shields.io/badge/Version-1.2.0-879D71?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Operational-879D71?style=for-the-badge)

---

**Military-inspired offline cryptographic desktop application.**

[Overview](#overview) •
[Features](#features) •
[Download](#download) •
[Installation](#installation)

</div>

---

## Overview

SPECTRE-6 is a military-inspired desktop encryption
application developed using Python and PySide6.

It provides authenticated message encryption and
decryption through a modern graphical interface,
featuring tactical aesthetics, smooth animations
and local cryptographic operations.

## Features

- Authenticated message encryption and decryption
- Secure random key generation
- Offline operation
- Animated startup sequence
- Smooth interface transitions
- Military-inspired dark interface
- Custom ghost emblem
- Encryption key visibility controls
- Clipboard integration
- Message export
- Keyboard shortcuts
- Standalone Windows executable

## Cryptographic Architecture

| Component | Implementation |
|---|---|
| Encryption scheme | Fernet |
| Cipher | AES-128-CBC |
| Authentication | HMAC-SHA256 |
| Key generation | Cryptographically secure randomness |
| Processing | Local / Offline |
| Framework | PySide6 |

## Download

The standalone Windows executable is intended
to be distributed through GitHub Releases.

Once published:

1. Open the Releases section.
2. Download SPECTRE-6.exe.
3. Launch the application.

No Python installation is required.

## Installation

To run from source, clone this repository
and open a terminal inside the project directory.

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
python main.py
```

## Project Structure

```text
SPECTRE-6/
├── assets/
│   └── logo.png
├── core/
│   ├── __init__.py
│   └── encryption.py
├── ui/
│   ├── animations.py
│   ├── splash_screen.py
│   ├── main_window.py
│   └── styles.qss
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Keyboard Shortcuts

| Shortcut | Operation |
|---|---|
| Ctrl + Enter | Process message |
| Ctrl + G | Generate key |
| Ctrl + S | Export message |
| Ctrl + 1 | Encryption mode |
| Ctrl + 2 | Decryption mode |
| Ctrl + Shift + X | Clear workspace |

## Technology Stack

- Python
- PySide6 / Qt
- Cryptography
- Fernet
- Qt Style Sheets
- PyInstaller

## Security Notice

SPECTRE-6 is an independent educational
cryptography and software engineering project.

It is not affiliated with any military,
government or intelligence organization.

The application has not undergone an independent
security audit and is not certified for classified
or mission-critical communications.

Users are responsible for protecting their
encryption keys and exported messages.

---

<div align="center">

**SPECTRE-6 // SPC-06**

*DEFENSIVE COMMUNICATIONS UNIT*

</div>

## Interface Preview

### Startup Sequence

![Startup](screenshots/startup.png)

### Encryption Workspace

![Encryption](screenshots/encryption.png)

### Decryption Workspace

![Decryption](screenshots/decryption.png)
