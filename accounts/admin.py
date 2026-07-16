from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = (
        "username",
        "full_name",
        "email",
        "phone",
        "role",
        "is_staff",
    )

    search_fields = (
        "username",
        "full_name",
        "email",
        "phone",
    )

    list_filter = (
        "role",
        "is_staff",
    )

    fieldsets = UserAdmin.fieldsets + (
        (
            "Additional Information",
            {
                "fields": (
                    "full_name",
                    "phone",
                    "address",
                    "role",
                )
            },
        ),
    )
