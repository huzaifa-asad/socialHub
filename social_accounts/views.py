from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import SocialPlatform
from .oauth.service import OAuthService


class InstagramConnectView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        _, authorization_url = (
            OAuthService.create_connection(
                user=request.user,
                platform=(
                    SocialPlatform.INSTAGRAM
                ),
            )
        )

        return Response({
            "authorization_url":
                authorization_url
        })