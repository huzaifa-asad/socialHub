from cryptography.fernet import Fernet

from django.conf import settings


class TokenEncryption:

    @staticmethod
    def _get_cipher():
        return Fernet(
            settings.FIELD_ENCRYPTION_KEY.encode()
        )

    @classmethod
    def encrypt(cls, value: str) -> str:

        if not value:
            return ""

        cipher = cls._get_cipher()

        encrypted = cipher.encrypt(
            value.encode()
        )

        return encrypted.decode()

    @classmethod
    def decrypt(cls, value: str) -> str:

        if not value:
            return ""

        cipher = cls._get_cipher()

        decrypted = cipher.decrypt(
            value.encode()
        )

        return decrypted.decode()