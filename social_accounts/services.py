from django.utils import timezone

from config.security.encryption import TokenEncryption

from .models import SocialAccount, SocialCredential


class CredentialService:

    @staticmethod
    def create_or_update(
        social_account: SocialAccount,
        access_token: str,
        refresh_token: str = "",
        expires_at=None,
        token_type: str = "Bearer",
        scopes=None,
    ):

        encrypted_access_token = (
            TokenEncryption.encrypt(
                access_token
            )
        )

        encrypted_refresh_token = (
            TokenEncryption.encrypt(
                refresh_token
            )
            if refresh_token
            else ""
        )

        credential, created = (
            SocialCredential.objects.update_or_create(
                social_account=social_account,
                defaults={
                    "access_token": encrypted_access_token,
                    "refresh_token": encrypted_refresh_token,
                    "expires_at": expires_at,
                    "token_type": token_type,
                    "scopes": scopes or [],
                },
            )
        )

        return credential

    @staticmethod
    def get_access_token(
        social_account: SocialAccount,
    ):

        credential = (
            social_account.credential
        )

        return TokenEncryption.decrypt(
            credential.access_token
        )

    @staticmethod
    def is_expired(
        social_account: SocialAccount,
    ):

        credential = social_account.credential

        if not credential.expires_at:
            return False

        return credential.expires_at <= timezone.now()