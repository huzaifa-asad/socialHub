import uuid
from django.conf import settings
from django.db import models


class SocialPlatform(models.TextChoices):

    INSTAGRAM = "instagram", "Instagram"
    FACEBOOK = "facebook", "Facebook"
    TIKTOK = "tiktok", "TikTok"
    YOUTUBE = "youtube", "YouTube"
    LINKEDIN = "linkedin", "LinkedIn"
    X = "x", "X"
    PINTEREST = "pinterest", "Pinterest"
    SNAPCHAT = "snapchat", "Snapchat"


class SocialAccount(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="social_accounts",
    )

    platform = models.CharField(
        max_length=30,
        choices=SocialPlatform.choices,
    )

    platform_user_id = models.CharField(
        max_length=255,
    )

    username = models.CharField(
        max_length=255,
        blank=True,
    )

    display_name = models.CharField(
        max_length=255,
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
                fields=[
                    "user",
                    "platform",
                    "platform_user_id",
                ],
                name="unique_social_account",
            )
        ]

    def __str__(self):
        return f"{self.user} - {self.platform}"
    

class SocialCredential(models.Model):

    social_account = models.OneToOneField(
        SocialAccount,
        on_delete=models.CASCADE,
        related_name="credential",
    )

    access_token = models.TextField()

    refresh_token = models.TextField(
        blank=True,
        default="",
    )
    
    metadata = models.JSONField(
        default=dict,
        blank=True,
    )

    token_type = models.CharField(
        max_length=50,
        default="Bearer",
    )

    expires_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    scopes = models.JSONField(
        default=list,
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    def __str__(self):
        return (
            f"Credentials - "
            f"{self.social_account.platform}"
        )
        

class OAuthConnection(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="oauth_connections",
    )

    platform = models.CharField(
        max_length=30,
        choices=SocialPlatform.choices,
    )

    state = models.CharField(
        max_length=255,
        unique=True,
    )

    code_verifier = models.CharField(
        max_length=255,
        blank=True,
    )

    redirect_uri = models.URLField()

    expires_at = models.DateTimeField()

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    def __str__(self):
        return (
            f"{self.user} - "
            f"{self.platform} OAuth"
        )