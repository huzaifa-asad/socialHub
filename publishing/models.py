import uuid

from django.db import models

from posts.models import SocialPost


class PublishingJobStatus(models.TextChoices):
    PENDING = "pending", "Pending"
    PROCESSING = "processing", "Processing"
    SUCCESS = "success", "Success"
    FAILED = "failed", "Failed"
    RETRYING = "retrying", "Retrying"


class PublishingJob(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )
    
    external_container_id = models.CharField(
        max_length=255,
        blank=True,
    )

    social_post = models.ForeignKey(
        SocialPost,
        on_delete=models.CASCADE,
        related_name="publishing_jobs",
    )

    status = models.CharField(
        max_length=30,
        choices=PublishingJobStatus.choices,
        default=PublishingJobStatus.PENDING,
    )

    attempt_count = models.PositiveIntegerField(
        default=0,
    )

    max_attempts = models.PositiveIntegerField(
        default=3,
    )

    scheduled_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    started_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    last_error = models.TextField(
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    def __str__(self):
        return f"Publishing Job {self.id}"


class PublishingAttempt(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    job = models.ForeignKey(
        PublishingJob,
        on_delete=models.CASCADE,
        related_name="attempts",
    )

    attempt_number = models.PositiveIntegerField()

    status = models.CharField(
        max_length=30,
    )

    response_code = models.PositiveIntegerField(
        null=True,
        blank=True,
    )

    response_data = models.JSONField(
        default=dict,
        blank=True,
    )

    error_message = models.TextField(
        blank=True,
    )

    started_at = models.DateTimeField(
        auto_now_add=True,
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["job", "attempt_number"],
                name="unique_job_attempt",
            )
        ]

    def __str__(self):
        return (
            f"Job {self.job_id} "
            f"Attempt {self.attempt_number}"
        )