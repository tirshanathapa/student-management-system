from django.contrib import admin
from .models import Course, Enrollment


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "code",
        "department",
        "credit_hours",
        "created_at",
    )

    search_fields = ("title", "code")
    list_filter = ("department",)
    ordering = ("title",)


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "student",
        "course",
        "enrolled_at",
        "status",
    )

    search_fields = (
        "student__full_name",
        "course__title",
    )

    list_filter = ("status", "course")
    ordering = ("-enrolled_at",)