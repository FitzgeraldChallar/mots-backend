from django.db import models

from config.base_models import BaseModel
from captains.models import Captain
from events.models import Event


class Recruit(BaseModel):
    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
    ]

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="recruits",
    )

    captain = models.ForeignKey(
        Captain,
        on_delete=models.CASCADE,
        related_name="recruits",
        null=True,
        blank=True,
    )
    

    full_name = models.CharField(max_length=200)

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
    )

    age = models.PositiveIntegerField()

    phone = models.CharField(
        max_length=20,
        unique=True,
    )

    church = models.CharField(max_length=200)

    community = models.CharField(max_length=200)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.full_name
    