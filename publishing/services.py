from django.db import transaction

from posts.models import (
    SocialPost,
    SocialPostStatus,
)

from .models import PublishingJob
from .tasks import publish_social_post


class PublishPostService:

    @staticmethod
    @transaction.atomic
    def create_jobs(post, social_accounts):

        jobs = []

        for account in social_accounts:

            social_post = SocialPost.objects.create(
                post=post,
                social_account=account,
                status=SocialPostStatus.QUEUED,
            )

            job = PublishingJob.objects.create(
                social_post=social_post,
            )

            jobs.append(job)

        transaction.on_commit(
            lambda: [
                publish_social_post.delay(
                    job.id
                )
                for job in jobs
            ]
        )

        return jobs