from django.contrib import admin
from django.urls import include, path
from django.shortcuts import redirect

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


def home(request):
    return redirect("/login/")


urlpatterns = [

    path(
        "admin/",
        admin.site.urls
    ),

    # JWT LOGIN
    path(
        "api/v1/auth/login/",
        TokenObtainPairView.as_view(),
        name="token-obtain-pair"
    ),

    # JWT REFRESH
    path(
        "api/v1/auth/refresh/",
        TokenRefreshView.as_view(),
        name="token-refresh"
    ),

    # BOOKINGS APP
    path(
        "",
        include("bookings.urls")
    ),
]