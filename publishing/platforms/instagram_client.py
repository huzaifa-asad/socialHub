import requests

from django.conf import settings


class InstagramAPIClient:

    BASE_URL = (
        "https://graph.facebook.com"
    )

    def __init__(
        self,
        access_token: str,
    ):

        self.access_token = access_token

        self.api_version = (
            settings.META_GRAPH_API_VERSION
        )

    def _url(self, path):

        return (
            f"{self.BASE_URL}/"
            f"{self.api_version}/"
            f"{path}"
        )

    def create_reel_container(
        self,
        instagram_user_id: str,
        video_url: str,
        caption: str = "",
        share_to_feed: bool = True,
    ):

        response = requests.post(
            self._url(
                f"{instagram_user_id}/media"
            ),
            params={
                "media_type": "REELS",
                "video_url": video_url,
                "caption": caption,
                "share_to_feed": (
                    str(
                        share_to_feed
                    ).lower()
                ),
                "access_token": (
                    self.access_token
                ),
            },
            timeout=30,
        )

        response.raise_for_status()

        return response.json()

    def get_container_status(
        self,
        container_id: str,
    ):

        response = requests.get(
            self._url(container_id),
            params={
                "fields": (
                    "status_code,status"
                ),
                "access_token": (
                    self.access_token
                ),
            },
            timeout=15,
        )

        response.raise_for_status()

        return response.json()

    def publish_container(
        self,
        instagram_user_id: str,
        container_id: str,
    ):

        response = requests.post(
            self._url(
                f"{instagram_user_id}/media_publish"
            ),
            params={
                "creation_id": container_id,
                "access_token": (
                    self.access_token
                ),
            },
            timeout=30,
        )

        response.raise_for_status()

        return response.json()