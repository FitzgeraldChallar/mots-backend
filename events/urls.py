from django.urls import path

from .views import ActiveEventAPIView

urlpatterns = [
    path(
        "active/",
        ActiveEventAPIView.as_view(),
        name="active-event",
    ),
]