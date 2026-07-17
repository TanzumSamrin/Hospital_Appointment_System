from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):

    doctor_name = serializers.CharField(
        source="user.full_name",
        read_only=True
    )

    class Meta:
        model = Doctor
        fields = [
            "id",
            "user",
            "doctor_name",
            "department",
            "specialization",
            "visiting_fee",
        ]