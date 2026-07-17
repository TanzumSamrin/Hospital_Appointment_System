from django.contrib import admin
from .models import Billing


@admin.register(Billing)
class BillingAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "appointment",
        "amount",
        "payment_status",
        "payment_date",
    )

    list_filter = (
        "payment_status",
    )

    search_fields = (
        "appointment__patient__full_name",
    )