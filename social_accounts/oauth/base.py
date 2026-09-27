from abc import ABC, abstractmethod


class BaseOAuthProvider(ABC):

    @abstractmethod
    def get_authorization_url(
        self,
        state: str,
    ) -> str:
        raise NotImplementedError

    @abstractmethod
    def exchange_code(
        self,
        code: str,
    ) -> dict:
        raise NotImplementedError

    @abstractmethod
    def get_account_info(
        self,
        access_token: str,
    ) -> dict:
        raise NotImplementedError

    @abstractmethod
    def refresh_token(
        self,
        refresh_token: str,
    ) -> dict:
        raise NotImplementedError