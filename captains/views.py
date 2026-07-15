from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.db.models import Count
from rest_framework.generics import RetrieveAPIView
from django.shortcuts import get_object_or_404

from .models import Captain
from .serializers import (
    CaptainSerializer,
    CaptainLeaderboardSerializer,
    CaptainDashboardSerializer,
)
from .lookup_serializer import CaptainLookupSerializer


class CaptainRegistrationAPIView(generics.CreateAPIView):
    queryset = Captain.objects.all()
    serializer_class = CaptainSerializer


class CaptainLookupAPIView(APIView):

    def get(self, request, captain_code):

        try:
            captain = Captain.objects.get(
                captain_code__iexact=captain_code
            )

        except Captain.DoesNotExist:

            return Response(
                {
                    "detail": "Captain not found."
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = CaptainLookupSerializer(captain)

        return Response(serializer.data)
    
class CaptainLeaderboardAPIView(generics.ListAPIView):
    serializer_class = CaptainLeaderboardSerializer

    def get_queryset(self):
        return (
            Captain.objects
            .annotate(
                recruit_count=Count("recruits")
            )
            .order_by(
                "-recruit_count",
                "-target",
                "created_at",
            )
        )
    
class CaptainDashboardAPIView(RetrieveAPIView):
    serializer_class = CaptainDashboardSerializer

    lookup_field = "captain_code"

    def get_object(self):
        return get_object_or_404(
            Captain,
            captain_code=self.kwargs["captain_code"],
        )
    
    