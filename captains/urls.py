from django.urls import path

from .views import (
    CaptainRegistrationAPIView,
    CaptainLookupAPIView,
    CaptainLeaderboardAPIView,
    CaptainDashboardAPIView,
)

urlpatterns = [

    path(
        "register/",
        CaptainRegistrationAPIView.as_view(),
        name="captain-register",
    ),

    path(
        "lookup/<str:captain_code>/",
        CaptainLookupAPIView.as_view(),
        name="captain-lookup",
    ),

    path(
        "leaderboard/",
        CaptainLeaderboardAPIView.as_view(),
        name="captain-leaderboard",
    ),

    path(
        "dashboard/<str:captain_code>/",
        CaptainDashboardAPIView.as_view(),
        name="captain-dashboard",
    ),

]
