from rest_framework import viewsets
from rest_framework.filters import (
    OrderingFilter,
    SearchFilter,
)

from django_filters.rest_framework import DjangoFilterBackend

from .models import Device
from .permissions import IsAdminOrReadOnly
from .serializers import DeviceSerializer


class DeviceViewSet(viewsets.ModelViewSet):
    """
    Production Device API

    Features:
    - CRUD Operations
    - JWT Authentication
    - Custom Permissions
    - Search
    - Filtering
    - Ordering
    """

    queryset = Device.objects.all()

    serializer_class = DeviceSerializer

    permission_classes = [
        IsAdminOrReadOnly,
    ]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_fields = [
        "status",
        "vendor",
        "location",
    ]

    search_fields = [
        "hostname",
        "vendor",
        "model",
        "location",
    ]

    ordering_fields = [
        "hostname",
        "vendor",
        "created_at",
        "updated_at",
    ]

    ordering = [
        "hostname",
    ]
