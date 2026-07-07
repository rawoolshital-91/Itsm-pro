from rest_framework import serializers
from .models import Device


class DeviceSerializer(serializers.ModelSerializer):
    """
    Serializer for the Device model.
    Converts Device objects to JSON and JSON to Device objects.
    """

    class Meta:
        model = Device
        fields = "__all__"
