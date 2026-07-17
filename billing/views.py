from django.utils import timezone

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Billing
from .serializers import BillingSerializer

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter


class BillingViewSet(viewsets.ModelViewSet):

    serializer_class = BillingSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def get_queryset(self):

        user = self.request.user

        if user.role == "admin":

            return Billing.objects.all()

        return Billing.objects.filter(
            appointment__patient=user
        )

    @action(
        detail=True,
        methods=["patch"]
    )

    def pay(self, request, pk=None):

        bill = self.get_object()

        if request.user.role != "admin":

            return Response(
                {
                    "error":
                    "Only admin can confirm payment."
                },
                status=403
            )

        bill.payment_status = "paid"

        bill.payment_date = timezone.now()

        bill.save()

        return Response(
            {
                "message":
                "Payment completed successfully."
            }
        )
    
    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
    ]

    filterset_fields = [
        "payment_status",
    ]

    search_fields = [
        "appointment__patient__full_name",
    ]