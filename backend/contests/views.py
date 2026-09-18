from django.utils import timezone
from rest_framework import generics

from .models import Contest
from .serializers import ContestSerializer


class ContestListView(generics.ListAPIView):
    serializer_class = ContestSerializer

    def get_queryset(self):
        queryset = Contest.objects.all()

        platform = self.request.query_params.get("platform")
        upcoming = self.request.query_params.get("upcoming")

        if platform:
            queryset = queryset.filter(platform=platform)

        if upcoming == "true":
            queryset = queryset.filter(
                start_time__gte=timezone.now()
            )

        return queryset