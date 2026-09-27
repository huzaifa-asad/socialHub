from django.db import transaction
from django.utils import timezone

from rest_framework.response import Response
from rest_framework.views import APIView

from .factory import get_oauth_provider

from ..models import (
    OAuthConnection,
    SocialAccount,
)

from ..services import CredentialService


class InstagramCallbackView(APIView):

    authentication_classes = []
    permission_classes = []

    def get(self, request):

        code = request.query_params.get(
            "code"
        )

        state = request.query_params.get(
            "state"
        )

        if not code or not state:
            return Response(
                {
                    "error":
                        "Missing code or state."
                },
                status=400,
            )

        try:

            connection = (
                OAuthConnection.objects.get(
                    state=state
                )
            )

        except OAuthConnection.DoesNotExist:

            return Response(
                {
                    "error":
                        "Invalid OAuth state."
                },
                status=400,
            )

        if (
            connection.expires_at
            <= timezone.now()
        ):

            connection.delete()

            return Response(
                {
                    "error":
                        "OAuth session expired."
                },
                status=400,
            )

        provider = get_oauth_provider(
            connection.platform
        )

        try:

            token_data = (
                provider.exchange_code(
                    code
                )
            )

            access_token = (
                token_data.get(
                    "access_token"
                )
            )

            if not access_token:
                return Response(
                    {
                        "error":
                            "Instagram did not "
                            "return an access token."
                    },
                    status=400,
                )

            account_data = (
                provider.get_account_info(
                    access_token
                )
            )

            with transaction.atomic():

                social_account, _ = (
                    SocialAccount.objects
                    .update_or_create(
                        user=connection.user,
                        platform=(
                            connection.platform
                        ),
                        platform_user_id=(
                            account_data["id"]
                        ),
                        defaults={
                            "username":
                                account_data.get(
                                    "username",
                                    "",
                                ),
                            "display_name":
                                account_data.get(
                                    "name",
                                    "",
                                ),
                        },
                    )
                )

                CredentialService.create_or_update(
                    social_account=social_account,
                    access_token=access_token,
                    refresh_token=(
                        token_data.get(
                            "refresh_token",
                            "",
                        )
                    ),
                    scopes=(
                        token_data.get(
                            "scope",
                            ""
                        ).split(",")
                    ),
                )

                connection.delete()

        except Exception as exc:

            return Response(
                {
                    "error":
                        "Instagram connection failed.",
                    "detail": str(exc),
                },
                status=400,
            )

        return Response({
            "success": True,
            "platform": (
                social_account.platform
            ),
            "account": {
                "id": str(
                    social_account.id
                ),
                "platform_user_id": (
                    social_account.platform_user_id
                ),
                "username": (
                    social_account.username
                ),
                "display_name": (
                    social_account.display_name
                ),
            },
        })