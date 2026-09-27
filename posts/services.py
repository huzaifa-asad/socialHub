from django.utils import timezone

from .models import (
    PostStatus,
    SocialPostStatus,
)


def update_post_status(post):
    social_posts = post.social_posts.all()

    if not social_posts.exists():
        return

    statuses = list(
        social_posts.values_list(
            "status",
            flat=True,
        )
    )

    if all(
        status == SocialPostStatus.PUBLISHED
        for status in statuses
    ):
        post.status = PostStatus.PUBLISHED
        post.published_at = timezone.now()

    elif all(
        status == SocialPostStatus.FAILED
        for status in statuses
    ):
        post.status = PostStatus.FAILED

    elif any(
        status == SocialPostStatus.PUBLISHED
        for status in statuses
    ):
        post.status = PostStatus.PARTIALLY_PUBLISHED

    elif any(
        status == SocialPostStatus.PUBLISHING
        for status in statuses
    ):
        post.status = PostStatus.PUBLISHING

    post.save(
        update_fields=[
            "status",
            "published_at",
            "updated_at",
        ]
    )