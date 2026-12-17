
from cryptography.fernet import Fernet, InvalidToken


class EncryptionEngine:
    """Core cryptographic engine for SPECTRE-6."""

    @staticmethod
    def generate_key() -> str:
        """Generate a new Fernet encryption key."""
        return Fernet.generate_key().decode("utf-8")

    @staticmethod
    def encrypt(message: str, key: str) -> str:
        """Encrypt a plaintext message."""

        if not message:
            raise ValueError("Message cannot be empty.")

        try:
            cipher = Fernet(key.strip().encode("utf-8"))
        except (ValueError, TypeError):
            raise ValueError("Invalid encryption key.") from None

        encrypted = cipher.encrypt(message.encode("utf-8"))

        return encrypted.decode("utf-8")

    @staticmethod
    def decrypt(message: str, key: str) -> str:
        """Decrypt an encrypted message."""

        if not message.strip():
            raise ValueError("Encrypted message cannot be empty.")

        try:
            cipher = Fernet(key.strip().encode("utf-8"))
        except (ValueError, TypeError):
            raise ValueError("Invalid encryption key.") from None

        try:
            decrypted = cipher.decrypt(
                message.strip().encode("utf-8")
            )

            return decrypted.decode("utf-8")

        except InvalidToken:
            raise ValueError(
                "Decryption failed. Incorrect key or corrupted message."
            ) from None
