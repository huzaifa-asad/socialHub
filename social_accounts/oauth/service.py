import secrets

from datetime import timedelta

from django.conf import settings
from django.utils import timezone

from .factory import get_oauth_provider

from ..models import OAuthConnection


class OAuthService:

    @staticmethod
    def create_connection(
        user,
        platform,
    ):

        state = secrets.token_urlsafe(32)

        redirect_uri = (
            settings.INSTAGRAM_REDIRECT_URI
            if platform == "instagram"
            else ""
        )

        connection = OAuthConnection.objects.create(
            user=user,
            platform=platform,
            state=state,
            redirect_uri=redirect_uri,
            expires_at=(
                timezone.now()
                + timedelta(minutes=10)
            ),
        )

        provider = get_oauth_provider(
            platform
        )

        authorization_url = (
            provider.get_authorization_url(
                state
            )
        )

        return (
            connection,
            authorization_url,
        )