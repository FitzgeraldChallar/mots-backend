from django.db import models

from config.base_models import BaseModel


class Event(BaseModel):
    STATUS_CHOICES = [
        ("upcoming", "Upcoming"),
        ("active", "Active"),
        ("completed", "Completed"),
    ]

    title = models.CharField(max_length=255)
    tagline = models.CharField(max_length=255)
    theme = models.CharField(max_length=255, blank=True)
    venue = models.CharField(max_length=255)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()

    flyer = models.ImageField(upload_to="events/")

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="upcoming",
    )

    def __str__(self):
        return self.title