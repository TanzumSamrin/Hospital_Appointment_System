from django.db.models import Sum
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from accounts.models import User
from doctors.models import Doctor
from appointments.models import Appointment
from billing.models import Billing


class DashboardView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role != "admin":

            return Response(
                {
                    "error": "Permission denied."
                },
                status=403
            )

        data = {

            "total_doctors":
                Doctor.objects.count(),

            "total_patients":
                User.objects.filter(
                    role="patient"
                ).count(),

            "total_appointments":
                Appointment.objects.count(),

            "pending_appointments":
                Appointment.objects.filter(
                    status="pending"
                ).count(),

            "completed_appointments":
                Appointment.objects.filter(
                    status="completed"
                ).count(),

            "cancelled_appointments":
                Appointment.objects.filter(
                    status="cancelled"
                ).count(),

            "total_revenue":
                Billing.objects.filter(
                    payment_status="paid"
                ).aggregate(
                    total=Sum("amount")
                )["total"] or 0

        }

        return Response(data)