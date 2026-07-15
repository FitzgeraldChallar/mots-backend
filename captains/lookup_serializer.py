from rest_framework import serializers

from .models import Captain


class CaptainLookupSerializer(serializers.ModelSerializer):
    recruit_count = serializers.IntegerField(
        source="recruits.count",
        read_only=True,
    )

    class Meta:
        model = Captain
        fields = (
            "captain_code",
            "full_name",
            "church_branch",
            "zone",
            "target",
            "recruit_count",
        )
        