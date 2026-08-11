from django.contrib import admin

from .models import (
    Parent,
    LSA_Profile,
    Booking_Request,
    Payment,
)


admin.site.register(Parent)
admin.site.register(LSA_Profile)
admin.site.register(Booking_Request)
admin.site.register(Payment)
admin.site.site_header = "LSA Service Booking & Payment Management System"
admin.site.site_title = "LSA Service Booking & Payment Management System"
admin.site.index_title = "LSA Service Booking & Payment Management System"