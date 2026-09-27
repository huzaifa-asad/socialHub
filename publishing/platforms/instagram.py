from django.db import transaction

from .base import BasePlatformAdapter
from .instagram_client import InstagramAPIClient

from social_accounts.services import (
    CredentialService,
)


class InstagramAdapter(
    BasePlatformAdapter
):

    def validate(self, post):

        if not post.media.exists():
            raise ValueError(
                "Instagram post requires media."
            )

        return True

    def publish(self, post):

        access_token = (
            CredentialService.get_access_token(
                self.social_account
            )
        )

        client = InstagramAPIClient(
            access_token=access_token
        )

        instagram_user_id = (
            self.social_account.platform_user_id
        )

        media = (
            post.media
            .select_related("media")
            .first()
        )

        if not media:
            raise ValueError(
                "No media available."
            )

        media_object = media.media

        video_url = media_object.file.url

        result = (
            client.create_reel_container(
                instagram_user_id=(
                    instagram_user_id
                ),
                video_url=video_url,
                caption=post.caption,
            )
        )

        container_id = result["id"]

        return {
            "container_id": container_id,
            "status": "container_created",
        }

    def get_capabilities(self):

        return {
            "photo": True,
            "video": True,
            "reel": True,
            "story": False,
            "text": False,
        }