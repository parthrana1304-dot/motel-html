from django.contrib import admin
from .models import (
    Motel,
    Room,
    Reservation,
    DailyRoomPerformance,
    Housekeeping,
    ShiftTask,

    HousekeepingDailyReport,
    HousekeepingStaffEntry,
    FrontDeskChecklistItem,
    TimeManagementItem
)

ADMIN_ORDERING = (
   
    ('shift', (
        'Motel',
        'ShiftTask',
        'Room', 
        'DailyRoomPerformance',
        'Housekeeping',
        'HousekeepingDailyReport',
        'HousekeepingStaffEntry',
        'FrontDeskChecklistItem',
        'TimeManagementItem',
            
    )),
    
    ('auth', (
        'User', 
        'Group'
    )),
    ('admin_interface', (
        'Theme', 
        
    )),
)
from django.contrib import admin

def get_app_list(self, request, app_label=None):
    app_dict = self._build_app_dict(request, app_label)
    
    if not app_dict:
        return
        
    NEW_ADMIN_ORDERING = []
    if app_label:
        for ao in ADMIN_ORDERING:
            if ao[0] == app_label:
                NEW_ADMIN_ORDERING.append(ao)
                break
    
    if not app_label:
        for app_key in list(app_dict.keys()):
            if not any(app_key in ao_app for ao_app in ADMIN_ORDERING):
                app_dict.pop(app_key)
    
    app_list = sorted(
        app_dict.values(), 
        key=lambda x: [ao[0] for ao in ADMIN_ORDERING].index(x['app_label'])
    )
     
    for app, ao in zip(app_list, NEW_ADMIN_ORDERING or ADMIN_ORDERING):
        if app['app_label'] == ao[0]:
            for model in list(app['models']):
                if not model['object_name'] in ao[1]:
                    app['models'].remove(model)
        app['models'].sort(key=lambda x: ao[1].index(x['object_name']))
    return app_list

admin.AdminSite.get_app_list = get_app_list

#==============================================================================

@admin.register(Motel)
class MotelAdmin(admin.ModelAdmin):
    list_display = ("name", "address", "total_rooms")
    search_fields = ("name",)


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("room_number", "room_type", "status", "motel")
    list_filter = ("room_type", "status", "motel")
    search_fields = ("room_number",)


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("guest_name", "room", "check_in", "check_out", "status", "revenue")
    list_filter = ("status", "source")
    search_fields = ("guest_name",)


@admin.register(DailyRoomPerformance)
class DailyRoomPerformanceAdmin(admin.ModelAdmin):
    list_display = (
        "date", "motel", "rooms_available", "rooms_sold_daily",
        "occupancy_percent", "ADR", "total_revenue"
    )
    list_filter = ("motel", "date")


@admin.register(Housekeeping)
class HousekeepingAdmin(admin.ModelAdmin):
    list_display = (
        "date", "hk1_name", "hk1_hours", "hk1_cost",
        "hk2_name", "total_labor_cost"
    )


@admin.register(ShiftTask)
class ShiftTaskAdmin(admin.ModelAdmin):
    list_display = ("shift", "shift_time", "task_category")
    list_filter = ("shift", "task_category")


@admin.register(HousekeepingDailyReport)
class HousekeepingDailyReportAdmin(admin.ModelAdmin):
    list_display = ("date", "motel")
    list_filter = ("date", "motel")


@admin.register(HousekeepingStaffEntry)
class HousekeepingStaffEntryAdmin(admin.ModelAdmin):
    list_display = ("report", "housekeeper_name", "total_hours", "rooms_cleaned")
    list_filter = ("report",)


@admin.register(FrontDeskChecklistItem)
class FrontDeskChecklistItemAdmin(admin.ModelAdmin):
    list_display = ("shift", "time_block", "order_index", "motel")
    list_filter = ("shift", "motel")
    search_fields = ("description",)


@admin.register(TimeManagementItem)
class TimeManagementItemAdmin(admin.ModelAdmin):
    list_display = ("sequence", "time_range", "motel")
    list_filter = ("motel",)

