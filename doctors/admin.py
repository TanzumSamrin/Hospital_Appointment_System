from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "user",
        "department",
        "specialization",
        "visiting_fee",
    )

    search_fields = (
        "user__full_name",
        "department",
        "specialization",
    )

    list_filter = (
        "department",
    )