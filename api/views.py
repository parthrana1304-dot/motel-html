from rest_framework import viewsets, permissions
from shift.models import (
    Motel,
    Room,
    Reservation,
    DailyRoomPerformance,
    Housekeeping,
    ShiftTask
)
from .serializers import (
    MotelSerializer,
    RoomSerializer,
    ReservationSerializer,
    DailyRoomPerformanceSerializer,
    HousekeepingSerializer,
    ShiftTaskSerializer
)


class MotelViewSet(viewsets.ModelViewSet):
    queryset = Motel.objects.all()
    serializer_class = MotelSerializer
    permission_classes = [permissions.IsAuthenticated]


class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.select_related("motel")
    serializer_class = RoomSerializer
    permission_classes = [permissions.IsAuthenticated]


class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.select_related("room", "room__motel")
    serializer_class = ReservationSerializer
    permission_classes = [permissions.IsAuthenticated]


class DailyRoomPerformanceViewSet(viewsets.ModelViewSet):
    queryset = DailyRoomPerformance.objects.select_related("motel")
    serializer_class = DailyRoomPerformanceSerializer
    permission_classes = [permissions.IsAuthenticated]


class HousekeepingViewSet(viewsets.ModelViewSet):
    queryset = Housekeeping.objects.all()
    serializer_class = HousekeepingSerializer
    permission_classes = [permissions.IsAuthenticated]


class ShiftTaskViewSet(viewsets.ModelViewSet):
    queryset = ShiftTask.objects.all()
    serializer_class = ShiftTaskSerializer
    permission_classes = [permissions.IsAuthenticated]
