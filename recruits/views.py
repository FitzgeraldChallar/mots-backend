from rest_framework import generics

from .models import Recruit
from .serializers import RecruitSerializer


class RecruitRegistrationAPIView(generics.CreateAPIView):

    queryset = Recruit.objects.all()

    serializer_class = RecruitSerializer