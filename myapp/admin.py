from django.contrib import admin
from .models import Users, Admins, Booking  # Match exactly the model names
# Register models to admin site
admin.site.register(Users)
admin.site.register(Admins)
admin.site.register(Booking)

