from django.db import models
from django.contrib.auth.models import User


# =======================
# MOTEL
# =======================
class Motel(models.Model):
    name = models.CharField(max_length=255)
    address = models.TextField()
    total_rooms = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


# =======================
# ROOMS
# =======================
class Room(models.Model):
    ROOM_TYPE_CHOICES = [
        ("Single", "Single"),
        ("Double", "Double"),
        ("Deluxe", "Deluxe"),
    ]

    ROOM_STATUS_CHOICES = [
        ("Available", "Available"),
        ("Occupied", "Occupied"),
        ("Maintenance", "Maintenance"),
    ]

    motel = models.ForeignKey(Motel, on_delete=models.CASCADE, related_name="rooms")
    room_number = models.CharField(max_length=50)
    room_type = models.CharField(max_length=50, choices=ROOM_TYPE_CHOICES)
    status = models.CharField(max_length=50, choices=ROOM_STATUS_CHOICES)
    last_inspection_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.motel.name} - Room {self.room_number}"


# =======================
# RESERVATIONS
# =======================
class Reservation(models.Model):
    STATUS_CHOICES = [
        ("Booked", "Booked"),
        ("Checked-in", "Checked-in"),
        ("No-show", "No-show"),
        ("Cancelled", "Cancelled"),
    ]

    SOURCE_CHOICES = [
        ("OTA", "OTA"),
        ("Direct", "Direct"),
        ("Corporate", "Corporate"),
    ]

    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="reservations")
    guest_name = models.CharField(max_length=255)
    check_in = models.DateTimeField()
    check_out = models.DateTimeField()
    source = models.CharField(max_length=50, choices=SOURCE_CHOICES)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES)
    revenue = models.DecimalField(max_digits=10, decimal_places=2)
    special_notes = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.guest_name} - {self.room}"


# =======================
# DAILY ROOM PERFORMANCE
# =======================
class DailyRoomPerformance(models.Model):
    date = models.DateField()
    motel = models.ForeignKey(Motel, on_delete=models.CASCADE)

    rooms_available = models.IntegerField()
    rooms_sold_daily = models.IntegerField()
    rooms_sold_weekly = models.IntegerField()

    occupancy_percent = models.DecimalField(max_digits=5, decimal_places=2)
    ADR = models.DecimalField(max_digits=10, decimal_places=2)
    total_revenue = models.DecimalField(max_digits=12, decimal_places=2)

    future_reservations = models.IntegerField()
    cash_deposit = models.DecimalField(max_digits=10, decimal_places=2)
    card_deposit = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.motel.name} - {self.date}"


# =======================
# HOUSEKEEPING
# =======================
class Housekeeping(models.Model):
    date = models.DateField()

    hk1_name = models.CharField(max_length=100)
    hk1_hours = models.DecimalField(max_digits=5, decimal_places=2)
    hk1_cost = models.DecimalField(max_digits=10, decimal_places=2)

    hk2_name = models.CharField(max_length=100, blank=True, null=True)
    hk2_hours = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    hk2_cost = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    total_labor_cost = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"Housekeeping - {self.date}"


# =======================
# SHIFT / TASK CHECKLIST
# =======================
class ShiftTask(models.Model):
    SHIFT_CHOICES = [
        ("Morning", "Morning"),
        ("Evening", "Evening"),
        ("Night", "Night"),
    ]

    shift = models.CharField(max_length=50, choices=SHIFT_CHOICES)
    shift_time = models.CharField(max_length=50)

    task_category = models.CharField(max_length=100)
    task_description = models.TextField()

    notes_verification = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.shift} - {self.task_category}"


# =======================
# HOUSEKEEPING DAILY REPORT
# =======================
class HousekeepingDailyReport(models.Model):
    motel = models.ForeignKey(Motel, on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateField()

    def __str__(self):
        return f"Housekeeping Report - {self.date}"


class HousekeepingStaffEntry(models.Model):
    report = models.ForeignKey(
        HousekeepingDailyReport, on_delete=models.CASCADE, related_name="staff_entries"
    )
    housekeeper_name = models.CharField(max_length=100, blank=True)
    total_hours = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    net_hours = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    rooms_cleaned = models.IntegerField(null=True, blank=True)
    avg_time_per_room = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.housekeeper_name or 'Housekeeper'} - {self.report.date}"


# =======================
# FRONT DESK CHECKLIST
# =======================
class FrontDeskChecklistItem(models.Model):
    motel = models.ForeignKey(Motel, on_delete=models.SET_NULL, null=True, blank=True)
    shift = models.CharField(max_length=50)
    time_block = models.CharField(max_length=50, blank=True)
    description = models.TextField()
    order_index = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.shift} - {self.order_index}"


# =======================
# TIME MANAGEMENT (GM)
# =======================
class TimeManagementItem(models.Model):
    motel = models.ForeignKey(Motel, on_delete=models.SET_NULL, null=True, blank=True)
    sequence = models.IntegerField()
    task = models.TextField()
    time_range = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.sequence} - {self.task[:30]}"
