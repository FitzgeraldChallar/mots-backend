from django.urls import path

from .views import RecruitRegistrationAPIView

urlpatterns = [
    path(
        "register/",
        RecruitRegistrationAPIView.as_view(),
        name="recruit-register",
    ),
]

