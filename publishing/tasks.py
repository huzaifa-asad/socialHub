from celery import shared_task

from publishing.platforms.instagram_client import (
    InstagramAPIClient,
)

from social_accounts.services import (
    CredentialService,
)

from posts.models import SocialAccount


@shared_task(
    bind=True,
    max_retries=10,
)
def check_instagram_container(
    self,
    social_account_id,
    container_id,
):

    try:

        social_account = (
            SocialAccount.objects.get(
                id=social_account_id
            )
        )

        access_token = (
            CredentialService.get_access_token(
                social_account
            )
        )

        client = InstagramAPIClient(
            access_token
        )

        result = (
            client.get_container_status(
                container_id
            )
        )

        status_code = result.get(
            "status_code"
        )

        if status_code == "FINISHED":

            published = (
                client.publish_container(
                    instagram_user_id=(
                        social_account
                        .platform_user_id
                    ),
                    container_id=container_id,
                )
            )

            return {
                "success": True,
                "container": result,
                "published": published,
            }

        if status_code in {
            "ERROR",
            "EXPIRED",
        }:

            raise RuntimeError(
                f"Instagram container failed: "
                f"{result}"
            )

        raise self.retry(
            countdown=10
        )

    except Exception as exc:

        raise self.retry(
            exc=exc,
            countdown=30,
        )