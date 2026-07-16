from rest_framework import serializers

from .models import Recruit
from captains.models import Captain
from events.utils import get_active_event


class RecruitSerializer(serializers.ModelSerializer):

    captain_code = serializers.CharField(
       write_only=True,
       required=False,
       allow_blank=True,
    )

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
      code = attrs.pop("captain_code", "").strip()

      event = get_active_event()

      attrs["event"] = event

      # Recruit registered with a Captain
      if code:
        try:
            captain = Captain.objects.get(
                captain_code=code,
                event=event,
            )

            attrs["captain"] = captain

        except Captain.DoesNotExist:
            raise serializers.ValidationError(
                {
                    "captain_code": "Invalid Captain Code."
                }
            )

      # Recruit registered without a Captain
      else:
        attrs["captain"] = None

      return attrs
    
    