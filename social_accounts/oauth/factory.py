from social_accounts.models import SocialPlatform

from .instagram import InstagramOAuthProvider
from .tiktok import TikTokOAuthProvider


PROVIDERS = {

    SocialPlatform.INSTAGRAM:
        InstagramOAuthProvider,

    SocialPlatform.TIKTOK:
        TikTokOAuthProvider,

}


def get_oauth_provider(platform):

    provider_class = PROVIDERS.get(
        platform
    )

    if provider_class is None:
        raise ValueError(
            f"Unsupported OAuth platform: {platform}"
        )

    return provider_class()