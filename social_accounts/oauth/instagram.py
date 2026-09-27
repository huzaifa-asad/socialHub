from urllib.parse import urlencode

import requests

from django.conf import settings

from .base import BaseOAuthProvider


class InstagramOAuthProvider(BaseOAuthProvider):

    AUTHORIZE_URL = (
        "https://www.instagram.com/oauth/authorize"
    )

    TOKEN_URL = (
        "https://api.instagram.com/oauth/access_token"
    )

    USER_INFO_URL = (
        "https://graph.instagram.com/me"
    )

    def get_authorization_url(
        self,
        state: str,
    ) -> str:

        params = {
            "client_id": settings.INSTAGRAM_CLIENT_ID,
            "redirect_uri": (
                settings.INSTAGRAM_REDIRECT_URI
            ),
            "response_type": "code",
            "scope": (
                "instagram_business_basic,"
                "instagram_business_content_publish"
            ),
            "state": state,
        }

        return (
            f"{self.AUTHORIZE_URL}"
            f"?{urlencode(params)}"
        )

    def exchange_code(
        self,
        code: str,
    ) -> dict:

        response = requests.post(
            self.TOKEN_URL,
            data={
                "client_id": (
                    settings.INSTAGRAM_CLIENT_ID
                ),
                "client_secret": (
                    settings.INSTAGRAM_CLIENT_SECRET
                ),
                "grant_type": "authorization_code",
                "redirect_uri": (
                    settings.INSTAGRAM_REDIRECT_URI
                ),
                "code": code,
            },
            timeout=15,
        )

        response.raise_for_status()

        return response.json()

    def get_account_info(
        self,
        access_token: str,
    ) -> dict:

        response = requests.get(
            self.USER_INFO_URL,
            params={
                "fields": (
                    "id,"
                    "username,"
                    "name,"
                    "account_type"
                ),
                "access_token": access_token,
            },
            timeout=15,
        )

        response.raise_for_status()

        return response.json()

    def refresh_token(
        self,
        refresh_token: str,
    ) -> dict:

        response = requests.get(
            "https://graph.instagram.com/"
            "refresh_access_token",
            params={
                "grant_type": "ig_refresh_token",
                "access_token": refresh_token,
            },
            timeout=15,
        )

        response.raise_for_status()

        return response.json()