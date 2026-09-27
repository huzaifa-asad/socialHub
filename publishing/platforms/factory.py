from social_accounts.models import SocialPlatform

from .instagram import InstagramAdapter


ADAPTERS = {
    SocialPlatform.INSTAGRAM: InstagramAdapter,
}


def get_platform_adapter(social_account):

    adapter_class = ADAPTERS.get(
        social_account.platform
    )

    if adapter_class is None:
        raise ValueError(
            f"Unsupported platform: "
            f"{social_account.platform}"
        )

    return adapter_class(social_account)