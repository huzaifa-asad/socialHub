from urllib.parse import urlencode

import requests

from django.conf import settings

from .base import BaseOAuthProvider


class TikTokOAuthProvider(
    BaseOAuthProvider
):

    AUTHORIZE_URL = (
        "https://www.tiktok.com/v2/auth/authorize/"
    )

    TOKEN_URL = (
        "https://open.tiktokapis.com/v2/oauth/token/"
    )

    USER_INFO_URL = (
        "https://open.tiktokapis.com/v2/user/info/"
    )

    def get_authorization_url(
        self,
        state: str,
    ) -> str:

        params = {
            "client_key": (
                settings.TIKTOK_CLIENT_KEY
            ),
            "response_type": "code",
            "scope": (
                "user.info.basic,"
                "video.publish"
            ),
            "redirect_uri": (
                settings.TIKTOK_REDIRECT_URI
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
                "client_key": (
                    settings.TIKTOK_CLIENT_KEY
                ),
                "client_secret": (
                    settings.TIKTOK_CLIENT_SECRET
                ),
                "code": code,
                "grant_type": (
                    "authorization_code"
                ),
                "redirect_uri": (
                    settings.TIKTOK_REDIRECT_URI
                ),
            },
            headers={
                "Content-Type":
                    "application/x-www-form-urlencoded",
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
                    "open_id,"
                    "union_id,"
                    "avatar_url,"
                    "display_name"
                )
            },
            headers={
                "Authorization":
                    f"Bearer {access_token}",
            },
            timeout=15,
        )

        response.raise_for_status()

        return response.json()

    def refresh_token(
        self,
        refresh_token: str,
    ) -> dict:

        response = requests.post(
            self.TOKEN_URL,
            data={
                "client_key": (
                    settings.TIKTOK_CLIENT_KEY
                ),
                "client_secret": (
                    settings.TIKTOK_CLIENT_SECRET
                ),
                "grant_type": "refresh_token",
                "refresh_token": refresh_token,
            },
            headers={
                "Content-Type":
                    "application/x-www-form-urlencoded",
            },
            timeout=15,
        )

        response.raise_for_status()

        return response.json()