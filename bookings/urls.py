from django.urls import path
from . import views

urlpatterns = [
    path(
        "",
        views.login_page,
        name="login-page"
    ),

    path(
        "login/",
        views.login_page,
        name="login"
    ),

    path(
        "signup/",
        views.signup_page,
        name="signup-page"
    ),

    path(
        "admin-signup/",
        views.admin_signup_page,
        name="admin-signup-page"
    ),

    path(
        "dashboard/",
        views.dashboard,
        name="dashboard"
    ),

    path(
        "lsa-search/",
        views.lsa_search_page,
        name="lsa-search-page"
    ),

    path(
        "booking-page/",
        views.booking_page,
        name="booking-page"
    ),

    path(
        "my-bookings/",
        views.my_bookings_page,
        name="my-bookings-page"
    ),

    path(
        "payment-page/",
        views.payment_page,
        name="payment-page"
    ),

    path(
        "api/signup/",
        views.signup_view,
        name="signup-api"
    ),

    path(
        "api/admin-signup/",
        views.admin_signup_view,
        name="admin-signup-api"
    ),

    path(
        "api/admin-login/",
        views.admin_login_view,
        name="admin-login-api"
    ),

    path(
        "api/v1/lsas/search/",
        views.LSASearchView.as_view(),
        name="lsa-search-api"
    ),

    path(
        "api/bookings/",
        views.create_booking_view,
        name="create-booking"
    ),

    path(
        "api/v1/bookings/",
        views.create_booking_view,
        name="create-booking-v1"
    ),

    path(
        "api/bookings/my/",
        views.my_bookings_view,
        name="my-bookings-api"
    ),

    path(
        "api/v1/bookings/my/",
        views.my_bookings_view,
        name="my-bookings-api-v1"
    ),

    path(
        "api/bookings/<int:booking_id>/delete/",
        views.delete_booking_view,
        name="delete-booking"
    ),

    path(
        "api/v1/bookings/<int:booking_id>/delete/",
        views.delete_booking_view,
        name="delete-booking-v1"
    ),

    path(
        "api/payments/",
        views.create_payment_view,
        name="create-payment"
    ),

    path(
        "api/v1/payments/",
        views.create_payment_view,
        name="create-payment-v1"
    ),

    path(
        "api/payments/calculate/",
        views.calculate_payment_view,
        name="calculate-payment"
    ),

    path(
        "api/v1/payments/calculate/",
        views.calculate_payment_view,
        name="calculate-payment-v1"
    ),
]