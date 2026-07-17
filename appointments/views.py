from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Appointment
from .serializers import AppointmentSerializer

from rest_framework.decorators import action
from rest_framework.response import Response




class AppointmentViewSet(viewsets.ModelViewSet):

    serializer_class = AppointmentSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def get_queryset(self):

        user = self.request.user

        if user.role == "admin":

            return Appointment.objects.all()

        elif user.role == "doctor":

            return Appointment.objects.filter(
                doctor__user=user
            )

        return Appointment.objects.filter(
            patient=user
        )

    def perform_create(self, serializer):

        serializer.save(
            patient=self.request.user
        )




    @action(
        detail=True,
        methods=["patch"]
    )
    def cancel(self, request, pk=None):

        appointment = self.get_object()

        if appointment.patient != request.user:

            return Response(

                {
                    "error":
                    "You cannot cancel this appointment."
                },

                status=403

            )

        appointment.status = "cancelled"

        appointment.save()

        return Response(

            {
                "message":
                "Appointment cancelled successfully."
            }

        )
    
    @action(
        detail=True,
        methods=["patch"]
    )
    def complete(self, request, pk=None):

        appointment = self.get_object()

        if request.user.role not in [
            "doctor",
            "admin"
        ]:

            return Response(

                {
                    "error":
                    "Permission denied."
                },

                status=403

            )

        appointment.status = "completed"

        appointment.save()

        return Response(

            {
                "message":
                "Appointment completed."
            }

        )
    filter_backends = [
    DjangoFilterBackend,
    SearchFilter,
    OrderingFilter,
    ]

    filterset_fields = [
        "status",
        "appointment_date",
    ]

    search_fields = [
        "doctor__user__full_name",
        "reason",
    ]

    ordering_fields = [
        "appointment_date",
        "appointment_time",
    ]