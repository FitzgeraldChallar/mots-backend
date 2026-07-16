from django.contrib import admin

from .models import Recruit


@admin.register(Recruit)
class RecruitAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "phone",
        "captain",
        "event",
        "created_at",
    )

    readonly_fields = (
        "full_name",
        "phone",
        "event",
        "gender",
        "phone",
        "church",
        "community",
        "captain",
        "event",
        "created_at",
    )

    search_fields = (
        "full_name",
        "phone",
        "captain__full_name",
        "captain__captain_code",
    )

    list_filter = (
        "event",
        "gender",
        "created_at",
    )

    ordering = ("-created_at",)

    