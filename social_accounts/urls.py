from django.urls import path

from .views import (
    InstagramConnectView,
)

from .oauth.views import (
    InstagramCallbackView,
)


urlpatterns = [

    path(
        "connect/instagram/",
        InstagramConnectView.as_view(),
        name="instagram-connect",
    ),

    path(
        "oauth/instagram/callback/",
        InstagramCallbackView.as_view(),
        name="instagram-callback",
    ),

]