import uuid

from django.conf import settings
from django.db import models
from social_accounts.models import SocialAccount


class MediaType(models.TextChoices):
    IMAGE = "image", "Image"
    VIDEO = "video", "Video"


class Media(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="media_files",
    )

    file = models.FileField(
        upload_to="media/%Y/%m/%d/",
    )

    media_type = models.CharField(
        max_length=20,
        choices=MediaType.choices,
    )

    original_filename = models.CharField(
        max_length=255,
    )

    file_size = models.PositiveBigIntegerField(
        default=0,
    )

    mime_type = models.CharField(
        max_length=100,
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    def __str__(self):
        return self.original_filename
    
class PostStatus(models.TextChoices):
    DRAFT = "draft", "Draft"
    SCHEDULED = "scheduled", "Scheduled"
    PUBLISHING = "publishing", "Publishing"
    PUBLISHED = "published", "Published"
    PARTIALLY_PUBLISHED = "partially_published", "Partially Published"
    FAILED = "failed", "Failed"


class Post(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts",
    )

    caption = models.TextField(
        blank=True,
    )

    status = models.CharField(
        max_length=30,
        choices=PostStatus.choices,
        default=PostStatus.DRAFT,
    )

    scheduled_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    published_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    def __str__(self):
        return f"{self.user} - {self.id}"

  
class PostMedia(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="media",
    )

    media = models.ForeignKey(
        Media,
        on_delete=models.CASCADE,
        related_name="post_media",
    )

    order = models.PositiveIntegerField(
        default=0,
    )

    class Meta:
        ordering = ["order"]

        constraints = [
            models.UniqueConstraint(
                fields=["post", "media"],
                name="unique_post_media",
            )
        ]

    def __str__(self):
        return f"{self.post_id} - {self.media_id}"
    
    
class SocialPostStatus(models.TextChoices):
    PENDING = "pending", "Pending"
    QUEUED = "queued", "Queued"
    PUBLISHING = "publishing", "Publishing"
    PUBLISHED = "published", "Published"
    FAILED = "failed", "Failed"
    CANCELLED = "cancelled", "Cancelled"


class SocialPost(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="social_posts",
    )

    social_account = models.ForeignKey(
        SocialAccount,
        on_delete=models.CASCADE,
        related_name="social_posts",
    )

    status = models.CharField(
        max_length=30,
        choices=SocialPostStatus.choices,
        default=SocialPostStatus.PENDING,
    )

    platform_post_id = models.CharField(
        max_length=255,
        blank=True,
    )

    platform_post_url = models.URLField(
        blank=True,
    )

    error_message = models.TextField(
        blank=True,
    )

    published_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["post", "social_account"],
                name="unique_post_social_account",
            )
        ]

    def __str__(self):
        return (
            f"{self.post_id} → "
            f"{self.social_account.platform}"
        )