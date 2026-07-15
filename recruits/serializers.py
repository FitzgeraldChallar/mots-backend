from rest_framework import serializers

from .models import Recruit
from captains.models import Captain
from events.utils import get_active_event


class RecruitSerializer(serializers.ModelSerializer):

    captain_code = serializers.CharField(write_only=True)

    class Meta:
        model = Recruit

        fields = [
            "id",
            "captain",
            "captain_code",
            "full_name",
            "gender",
            "age",
            "phone",
            "church",
            "community",
            "created_at",
        ]

        read_only_fields = (
            "captain",
            "id",
            "created_at",
        )

    def validate(self, attrs):

        code = attrs.pop("captain_code")

        event = get_active_event()

        try:
            captain = Captain.objects.get(
                captain_code=code,
                event=event,
            )

        except Captain.DoesNotExist:

            raise serializers.ValidationError(
                {
                    "captain_code": "Invalid Captain Code."
                }
            )

        attrs["captain"] = captain
        attrs["event"] = event

        return attrs