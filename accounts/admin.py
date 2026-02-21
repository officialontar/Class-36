from django.contrib import admin
from django.utils.html import format_html
from .models import Students


@admin.register(Students)
class StudentsAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "student_id",
        "date_of_birth",
        "department",
        "emil",
        "phone",
        "address",
        "image_link",
    )

    search_fields = ("name", "student_id", "emil", "phone")
    list_filter = ("department",)
    ordering = ("id",)
    

    def image_link(self, obj):
        if obj.images:
            return format_html(
                '<a href="{}" target="_blank">View Image</a>',
                obj.images.url
            )
        return "-"

    image_link.short_description = "Image"