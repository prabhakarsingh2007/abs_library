from django.contrib import admin
from .models import Branch, Facility, Seat, StudentBooking, ContactMessage

# Register models
admin.site.register(Branch)
admin.site.register(Facility)
admin.site.register(Seat)
admin.site.register(StudentBooking)
admin.site.register(ContactMessage)