from rest_framework import serializers
from .models import Appointment
from datetime import date



class AppointmentSerializer(serializers.ModelSerializer):

    patient_name = serializers.CharField(
        source="patient.full_name",
        read_only=True
    )

    doctor_name = serializers.CharField(
        source="doctor.user.full_name",
        read_only=True
    )

    

    def validate(self, attrs):

        appointment_date = attrs.get("appointment_date")
        appointment_time = attrs.get("appointment_time")
        doctor = attrs.get("doctor")

    # Past Date Check
        if appointment_date < date.today():
            raise serializers.ValidationError(
                {
                    "appointment_date":
                    "Past date is not allowed."
                }
            )

    # Duplicate Booking Check

        qs = Appointment.objects.filter(
            doctor=doctor,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
        )

        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)

        if qs.exists():

            raise serializers.ValidationError(
                {
                    "appointment":
                    "Doctor already has an appointment at this time."
                }
            )

        return attrs
    

    class Meta:
        model = Appointment
        fields = [
            "id",
            "patient",
            "patient_name",
            "doctor",
            "doctor_name",
            "appointment_date",
            "appointment_time",
            "reason",
            "status",
            "created_at",
        ]

        read_only_fields = (
            "patient",
            "status",
            "created_at",
        )

    def create(self, validated_data):
        validated_data["patient"] = self.context["request"].user
        return super().create(validated_data)