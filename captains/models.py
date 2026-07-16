from django.db import models

from config.base_models import BaseModel
from events.models import Event
from common.utils.code_generator import generate_captain_code


class Captain(BaseModel):
    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
    ]

    AGE_RANGE_CHOICES = [
        ("12-18", "12 - 18"),
        ("19-26", "19 - 26"),
        ("27-35", "27 - 35"),
        ("36-50", "36 - 50"),
        ("51-75", "51 - 75"),
        ("76+", "76 and above"),
    ]

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="captains",
    )

    captain_code = models.CharField(
        max_length=20,
        unique=True,
        editable=False,
    )

    full_name = models.CharField(max_length=200)

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
    )

    age_range = models.CharField(
        max_length=10,
        choices=AGE_RANGE_CHOICES,
        default="19-26",
    )

    whatsapp_number = models.CharField(
        max_length=20,
        blank=True,
    )

    phone = models.CharField(
        max_length=20,
        unique=True,
    )

    email = models.EmailField(
        blank=True,
        null=True,
    )

    church_branch = models.CharField(max_length=200)

    zone = models.CharField(max_length=200)

    target = models.PositiveIntegerField()

    occupation = models.CharField(
        max_length=200,
        blank=True,
    )

    address = models.TextField(
        blank=True,
    )

    def save(self, *args, **kwargs):
     if not self.captain_code:
        while True:
            code = generate_captain_code()

            if not Captain.objects.filter(captain_code=code).exists():
                self.captain_code = code
                break

     super().save(*args, **kwargs)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} ({self.captain_code})"
    
