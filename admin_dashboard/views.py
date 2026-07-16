from django.db.models import Count, Sum
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from rest_framework.views import APIView

from captains.models import Captain
from recruits.models import Recruit


class AdminDashboardAPIView(APIView):
  permission_classes = [IsAdminUser]

  def get(self, request):
    total_captains = Captain.objects.count()

    total_recruits = Recruit.objects.count()

    # NEW STATISTICS
    captain_registrations = Recruit.objects.filter(
        captain__isnull=False
    ).count()

    independent_registrations = Recruit.objects.filter(
        captain__isnull=True
    ).count()

    churches = (
        Captain.objects
        .values("church_branch")
        .distinct()
        .count()
    )

    total_target = (
        Captain.objects.aggregate(
            total=Sum("target")
        )["total"] or 0
    )

    progress = 0

    if total_target > 0:
        progress = round(
            (total_recruits / total_target) * 100,
            1,
        )

    top_captains = (
        Captain.objects
        .annotate(
            recruit_count=Count("recruits")
        )
        .order_by("-recruit_count", "full_name")[:10]
        .values(
            "captain_code",
            "full_name",
            "church_branch",
            "target",
            "recruit_count",
        )
    )

    church_statistics = (
        Captain.objects
        .values("church_branch")
        .annotate(
            recruits=Count("recruits")
        )
        .order_by("-recruits")
    )

    recent_recruits = (
        Recruit.objects
        .select_related("captain")
        .order_by("-created_at")[:10]
        .values(
            "full_name",
            "created_at",
            "captain__captain_code",
            "captain__full_name",
            "captain__church_branch",
        )
    )

    return Response({
        "total_captains": total_captains,
        "total_recruits": total_recruits,

        # NEW
        "captain_registrations": captain_registrations,
        "independent_registrations": independent_registrations,

        "churches": churches,
        "progress": progress,
        "top_captains": list(top_captains),
        "church_statistics": list(church_statistics),
        "recent_recruits": list(recent_recruits),
    })
  