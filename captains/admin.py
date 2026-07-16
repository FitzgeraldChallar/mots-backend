from django.contrib import admin
from django.utils.html import format_html
from .models import Captain
from recruits.models import Recruit


class RecruitInline(admin.TabularInline):
    model = Recruit
    extra = 0
    fields = (
        "full_name",
        "phone",
        "gender",
        "church",
        "created_at",
    )
    readonly_fields = (
        "created_at",
        "full_name",
        "phone",
        "gender",
        "church",
        "created_at",
    )
    show_change_link = True


@admin.register(Captain)
class CaptainAdmin(admin.ModelAdmin):
    list_display = (
        "captain_code",
        "full_name",
        "age_range",
        "phone",
        "whatsapp_number",
        "target",
        "recruit_count",
        "progress_percentage",
        "event",
        "created_at",
    )
    readonly_fields = (
        "captain_code",
        "full_name",
        "age_range",
        "phone",
        "gender",
        "email",
        "church_branch",
        "zone",
        "occupation",
        "address",
        "whatsapp_number",
        "target",
        "recruit_count",
        "event",
        "performance_summary",
    )
    fieldsets = (
        (
            "Captain Information",
            {
                "fields": (
                    "captain_code",
                    "full_name",
                    "gender",
                    "age_range",
                    "phone",
                    "whatsapp_number",
                    "email",
                    "church_branch",
                    "zone",
                    "target",
                    "occupation",
                    "address",
                    "event",
                )
            },
        ),
        (
            "Recruitment Performance",
            {"fields": ("performance_summary",)},
        ),
    )
    search_fields = (
        "captain_code",
        "full_name",
        "phone",
        "whatsapp_number",
    )
    list_filter = (
        "event",
        "gender",
        "created_at",
    )
    ordering = ("-created_at",)
    inlines = [RecruitInline]

    def recruit_count(self, obj):
        return obj.recruits.count()

    recruit_count.short_description = "Recruits"

    def progress_percentage(self, obj):
        if obj.target == 0:
            return "0%"
        percentage = round((obj.recruits.count() / obj.target) * 100)
        return f"{percentage}%"

    progress_percentage.short_description = "Progress"

    def performance_summary(self, obj):
        recruited = obj.recruits.count()
        remaining = max(obj.target - recruited, 0)
        percentage = (
            0 if obj.target == 0 else round((recruited / obj.target) * 100)
        )
        color = "#28a745"
        if percentage < 50:
            color = "#dc3545"
        elif percentage < 80:
            color = "#ffc107"
        return format_html(
            """
            <div style="padding:20px;border-radius:10px;background:#f8f9fa;color:#000000;">
                <h2>Recruitment Summary</h2>
                <p><strong>Target:</strong> {}</p>
                <p><strong>Current Recruits:</strong> {}</p>
                <p><strong>Remaining:</strong> {}</p>
                <p><strong>Progress:</strong> {}%</p>
                <div style="
                    width:100%;
                    height:25px;
                    background:#ddd;
                    border-radius:30px;
                    overflow:hidden;
                ">
                    <div style="
                        width:{}%;
                        height:25px;
                        background:{};
                    ">
                    </div>
                </div>
            </div>
            """,
            obj.target,
            recruited,
            remaining,
            percentage,
            percentage,
            color,
        )

    performance_summary.short_description = ""
