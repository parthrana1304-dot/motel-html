from rest_framework import serializers
from shift.models import (
    Motel,
    Room,
    Reservation,
    DailyRoomPerformance,
    Housekeeping,
    ShiftTask
)


class MotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Motel
        fields = "__all__"


class RoomSerializer(serializers.ModelSerializer):
    motel_name = serializers.ReadOnlyField(source="motel.name")

    class Meta:
        model = Room
        fields = "__all__"


class ReservationSerializer(serializers.ModelSerializer):
    room_number = serializers.ReadOnlyField(source="room.room_number")
    motel_name = serializers.ReadOnlyField(source="room.motel.name")

    class Meta:
        model = Reservation
        fields = "__all__"


class DailyRoomPerformanceSerializer(serializers.ModelSerializer):
    motel_name = serializers.ReadOnlyField(source="motel.name")

    class Meta:
        model = DailyRoomPerformance
        fields = "__all__"


class HousekeepingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Housekeeping
        fields = "__all__"


class ShiftTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShiftTask
        fields = "__all__"
