from rest_framework import viewsets

from django_filters.rest_framework import DjangoFilterBackend

from rest_framework.filters import (
    SearchFilter,
    OrderingFilter,
)

from .models import Doctor
from .serializers import DoctorSerializer

from accounts.permissions import IsAdminOrReadOnly



class DoctorViewSet(viewsets.ModelViewSet):

    queryset = Doctor.objects.select_related("user").all()

    serializer_class = DoctorSerializer

    permission_classes = [IsAdminOrReadOnly]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_fields = [
        "department",
    ]

    search_fields = [
        "user__full_name",
        "specialization",
    ]

    ordering_fields = [
        "visiting_fee",
        "department",
    ]