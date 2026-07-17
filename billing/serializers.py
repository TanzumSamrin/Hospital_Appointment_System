from rest_framework import serializers
from .models import Billing


class BillingSerializer(serializers.ModelSerializer):

    patient = serializers.CharField(
        source="appointment.patient.full_name",
        read_only=True
    )

    doctor = serializers.CharField(
        source="appointment.doctor.user.full_name",
        read_only=True
    )

    class Meta:
        model = Billing
        fields = [
            "id",
            "appointment",
            "patient",
            "doctor",
            "amount",
            "payment_status",
            "payment_date",
            "created_at",
        ]

        read_only_fields = (
            "amount",
            "payment_date",
            "created_at",
        )


    def create(self, validated_data):

        appointment = validated_data["appointment"]

        validated_data["amount"] = (
            appointment.doctor.visiting_fee
        )

        return super().create(validated_data)