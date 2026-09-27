from abc import ABC, abstractmethod


class BasePlatformAdapter(ABC):

    def __init__(self, social_account):
        self.social_account = social_account

    @abstractmethod
    def validate(self, post):
        """
        Validate whether the post can be
        published to this platform.
        """
        raise NotImplementedError

    @abstractmethod
    def publish(self, post):
        """
        Publish content to the platform.
        """
        raise NotImplementedError

    @abstractmethod
    def get_capabilities(self):
        """
        Return supported content types.
        """
        raise NotImplementedError