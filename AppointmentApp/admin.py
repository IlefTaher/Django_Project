from django.contrib import admin

from AppointmentApp.models import Appointment

# Register your models here.
#admin.site.register(Appointment)
#class AppointmentAdmin(admin.ModelAdmin):
    #list_display=("reason","status","appointment_date")
    # 
@admin.action(description="Mark selected appointments as confirmed")
def confirmed_appointments(model, req, queryset):
    queryset.update(status="CONFIRMED")
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    actions=[confirmed_appointments]
    list_display=("reason","status","appointment_date")
    list_filter=("status","appointment_date")
    list_editable=("status",)
    search_fields=("status","reason")
    ordering=("-appointment_date",)
    list_per_page=2
    fieldsets=(
        ('Description',{'fields':("reason","status","prescription")}, ('Date+Duration',{'fields':("appointment_date","duration_minutes")}), ('Relations',{'fields':("doctor","patient")}),('Planification',{'fields':("created_at","updated_at")}),
    ))
    readonly_fields=("created_at","updated_at")


