from rest_framework import serializers

from .models import Captain
from events.utils import get_active_event
from recruits.models import Recruit


class CaptainSerializer(serializers.ModelSerializer):

    class Meta:
        model = Captain
        fields = [
            "id",
            "captain_code",
            "full_name",
            "gender",
            "phone",
            "email",
            "church_branch",
            "zone",
            "target",
            "occupation",
            "address",
            "created_at",
        ]

        read_only_fields = (
            "id",
            "captain_code",
            "created_at",
        )

    def create(self, validated_data):

        validated_data["event"] = get_active_event()

        return Captain.objects.create(**validated_data)
    
class CaptainLeaderboardSerializer(serializers.ModelSerializer):
    recruit_count = serializers.IntegerField(read_only=True)

    progress = serializers.SerializerMethodField()

    rank = serializers.SerializerMethodField()

    class Meta:
        model = Captain

        fields = [
            "rank",
            "captain_code",
            "full_name",
            "church_branch",
            "zone",
            "target",
            "recruit_count",
            "progress",
        ]

    def get_progress(self, obj):
        if obj.target == 0:
            return 0

        return round(
            (obj.recruit_count / obj.target) * 100,
            1,
        )

    def get_rank(self, obj):
        queryset = self.context["view"].get_queryset()

        ids = list(
            queryset.values_list(
                "id",
                flat=True,
            )
        )

        return ids.index(obj.id) + 1
    
class RecentRecruitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recruit
        fields = [
            "full_name",
            "created_at",
        ]


class CaptainDashboardSerializer(serializers.ModelSerializer):
    recruit_count = serializers.SerializerMethodField()

    progress = serializers.SerializerMethodField()

    recent_recruits = serializers.SerializerMethodField()

    class Meta:
        model = Captain

        fields = [
            "captain_code",
            "full_name",
            "age_range",
            "phone",
            "whatsapp_number",
            "church_branch",
            "zone",
            "target",
            "recruit_count",
            "progress",
            "recent_recruits",
        ]

    def get_recruit_count(self, obj):
        return obj.recruits.count()

    def get_progress(self, obj):
        if obj.target == 0:
            return 0

        return round(
            (obj.recruits.count() / obj.target) * 100,
            1,
        )

    def get_recent_recruits(self, obj):
        recruits = (
            obj.recruits
            .order_by("-created_at")[:10]
        )

        return RecentRecruitSerializer(
            recruits,
            many=True,
        ).data
    