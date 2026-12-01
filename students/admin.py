from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "full_name",
        "email",
        "roll_number",
        "department",
        "phone",
        "is_active",
    )

    search_fields = (
        "full_name",
        "email",
        "roll_number",
    )

    list_filter = (
        "department",
        "is_active",
    )

    ordering = ("full_name",)
