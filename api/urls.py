from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    MotelViewSet,
    RoomViewSet,
    ReservationViewSet,
    DailyRoomPerformanceViewSet,
    HousekeepingViewSet,
    ShiftTaskViewSet
)

router = DefaultRouter()
router.register(r"motels", MotelViewSet)
router.register(r"rooms", RoomViewSet)
router.register(r"reservations", ReservationViewSet)
router.register(r"daily-performance", DailyRoomPerformanceViewSet)
router.register(r"housekeeping", HousekeepingViewSet)
router.register(r"shift-tasks", ShiftTaskViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
