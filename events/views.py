from rest_framework import generics

from .models import Event
from .serializers import EventSerializer


class ActiveEventAPIView(generics.RetrieveAPIView):

    serializer_class = EventSerializer

    def get_object(self):
        return Event.objects.get(status="active")