from django.contrib import admin
from flights.models import Flight, Airport, Passenger


# Register your models here.
class FlightAdmin(admin.ModelAdmin):
    list_display = ('id', 'origin', 'destination', 'duration')


admin.site.register(Flight, FlightAdmin)
admin.site.register(Airport)
admin.site.register(Passenger)
