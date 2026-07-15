from rest_framework.exceptions import ValidationError

from .models import Event


def get_active_event():
    """
    Returns the currently active event.
    """

    try:
        return Event.objects.get(status="active")

    except Event.DoesNotExist:
        raise ValidationError(
            "There is no active event at the moment."
        )
    