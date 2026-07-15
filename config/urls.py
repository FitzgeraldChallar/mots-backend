from django.contrib import admin
from django.urls import include, path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

admin.site.site_header = "Move of the Spirit Administration"
admin.site.site_title = "Move of the Spirit Admin"
admin.site.index_title = "Welcome to Move of the Spirit, 2026"

urlpatterns = [
    path("admin/", admin.site.urls),

    path("api/events/", include("events.urls")),

    path("api/captains/", include("captains.urls")),

    path("api/recruits/", include("recruits.urls")),

    path("api/dashboard/", include("admin_dashboard.urls")),

    path(
       "api/token/",
       TokenObtainPairView.as_view(),
       name="token_obtain_pair",
       ),

    path(
       "api/token/refresh/",
       TokenRefreshView.as_view(),
       name="token_refresh",
    ),
]
