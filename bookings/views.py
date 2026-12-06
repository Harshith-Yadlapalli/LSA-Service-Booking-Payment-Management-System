from decimal import Decimal

from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.db import transaction
from django.shortcuts import render
from django.db.models import Exists, OuterRef

from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import ListAPIView
from rest_framework.permissions import IsAuthenticated, AllowAny

from .pagination import LSAPagination
from .models import LSA_Profile, Booking_Request, Parent
from .serializers import (
    LSASerializer,
    BookingSerializer,
    PaymentSerializer,
)

from .services import (
    create_booking,
    create_payment,
    calculate_payment_amount,
)


def login_page(request):
    return render(
        request,
        "bookings/login.html"
    )


def signup_page(request):
    return render(
        request,
        "bookings/signup.html"
    )


def admin_signup_page(request):
    return render(
        request,
        "bookings/admin_signup.html"
    )


def dashboard(request):
    return render(
        request,
        "bookings/dashboard.html"
    )


def lsa_search_page(request):
    return render(
        request,
        "bookings/lsa_search.html"
    )


def booking_page(request):
    return render(
        request,
        "bookings/booking.html"
    )


def my_bookings_page(request):
    return render(
        request,
        "bookings/my_bookings.html"
    )


def payment_page(request):
    return render(
        request,
        "bookings/payment.html"
    )


def get_or_create_parent_profile(user):
    if user.is_staff or user.is_superuser:
        return None

    try:
        return user.parent_profile
    except Parent.DoesNotExist:
        existing_parent = Parent.objects.filter(
            email=user.email,
            user__isnull=True
        ).first()

        if existing_parent:
            existing_parent.user = user
            existing_parent.save(update_fields=["user"])
            return existing_parent

        name = user.get_full_name().strip() or user.username

        return Parent.objects.create(
            user=user,
            name=name,
            email=user.email or "",
            phone=""
        )


@api_view(["POST"])
@permission_classes([AllowAny])

def signup_view(request):

    username = request.data.get("username")
    email = request.data.get("email", "")
    password = request.data.get("password")
    name = request.data.get("name", "").strip()
    phone = request.data.get("phone", "").strip()
    confirm_password = request.data.get("confirm_password")


    # --------------------------------
    # Required fields
    # --------------------------------

    if not username:
        return Response(
            {
                "error": "Username is required."
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    if not email:
        return Response(
            {
                "error": "Email is required."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    if not phone:
        return Response(
            {
                "error": "Phone number is required."
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    if not password:
        return Response(
            {
                "error": "Password is required."
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    if not confirm_password:
        return Response(
            {
                "error": "Confirm password is required."
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    # --------------------------------
    # Password validation
    # --------------------------------

    if password != confirm_password:

        return Response(
            {
                "error": "Passwords do not match."
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    if len(password) < 6:

        return Response(
            {
                "error":
                    "Password must contain at least 6 characters."
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    # --------------------------------
    # Username validation
    # --------------------------------

    if User.objects.filter(
        username=username
    ).exists():

        return Response(
            {
                "error":
                    "Username already exists."
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    # --------------------------------
    # Email validation
    # --------------------------------

    if User.objects.filter(
        email=email
    ).exists():

        return Response(
            {
                "error":
                    "Email already exists."
            },
            status=status.HTTP_400_BAD_REQUEST
        )


    # --------------------------------
    # Create user
    # --------------------------------

    user = User.objects.create_user(
        username=username,
        email=email,
        password=password
    )

    user.is_staff = False
    user.is_superuser = False
    user.save()

    if not name:
        name = username

    try:
        with transaction.atomic():
            Parent.objects.create(
                user=user,
                name=name,
                email=email,
                phone=phone
            )
    except Exception as error:
        user.delete()

        return Response(
            {
                "error": "Unable to create parent profile."
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


    # --------------------------------
    # Success
    # --------------------------------

    return Response(
        {
            "message":
                "User account created successfully.",

            "username":
                user.username
        },
        status=status.HTTP_201_CREATED
    )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def admin_signup_view(request):

    if not request.user.is_superuser:
        return Response(
            {
                "error": "Only administrators can create administrator accounts."
            },
            status=status.HTTP_403_FORBIDDEN
        )

    username = request.data.get("username")
    email = request.data.get("email", "")
    password = request.data.get("password")
    confirm_password = request.data.get("confirm_password")

    if not username or not email or not password or not confirm_password:
        return Response(
            {
                "error": "All fields are required."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    if password != confirm_password:
        return Response(
            {
                "error": "Passwords do not match."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    if len(password) < 8:
        return Response(
            {
                "error": "Admin password must contain at least 8 characters."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    if User.objects.filter(username=username).exists():
        return Response(
            {
                "error": "Username already exists."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    if User.objects.filter(email=email).exists():
        return Response(
            {
                "error": "Email already exists."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    user = User.objects.create_superuser(
        username=username,
        email=email,
        password=password
    )

    return Response(
        {
            "message": "Administrator account created successfully.",
            "username": user.username,
            "email": user.email
        },
        status=status.HTTP_201_CREATED
    )


@api_view(["POST"])
@permission_classes([AllowAny])
def admin_login_view(request):

    username = request.data.get("username")
    password = request.data.get("password")

    if not username or not password:
        return Response(
            {
                "error": "Username and password are required."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    user = authenticate(
        request=request,
        username=username,
        password=password
    )

    if user is None:
        return Response(
            {
                "error": "Invalid administrator credentials."
            },
            status=status.HTTP_401_UNAUTHORIZED
        )

    if not user.is_active:
        return Response(
            {
                "error": "This account is inactive."
            },
            status=status.HTTP_403_FORBIDDEN
        )

    if not user.is_staff:
        return Response(
            {
                "error": "This account does not have administrator access."
            },
            status=status.HTTP_403_FORBIDDEN
        )

    login(request, user)

    return Response(
        {
            "message": "Admin login successful.",
            "username": user.username,
            "is_staff": user.is_staff,
            "is_superuser": user.is_superuser,
            "redirect": "/admin/"
        },
        status=status.HTTP_200_OK
    )


class LSASearchView(ListAPIView):

    serializer_class = LSASerializer
    pagination_class = LSAPagination
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        queryset = LSA_Profile.objects.filter(
            is_active=True
        )

        skill = self.request.query_params.get("skill")

        if skill:
            queryset = queryset.filter(
                skills__icontains=skill
            )

        min_rate = self.request.query_params.get("min_rate")

        if min_rate:
            queryset = queryset.filter(
                hourly_rate__gte=min_rate
            )

        max_rate = self.request.query_params.get("max_rate")

        if max_rate:
            queryset = queryset.filter(
                hourly_rate__lte=max_rate
            )

        available_from = self.request.query_params.get(
            "available_from"
        )

        available_to = self.request.query_params.get(
            "available_to"
        )

        if available_from and available_to:

            overlapping_bookings = Booking_Request.objects.filter(
                lsa=OuterRef("pk"),
                start_time__lt=available_to,
                end_time__gt=available_from
            )

            queryset = queryset.annotate(
                has_overlap=Exists(
                    overlapping_bookings
                )
            ).filter(
                has_overlap=False
            )

        return queryset.order_by("id")


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def create_booking_view(request):
    parent = get_or_create_parent_profile(request.user)

    if parent is None:
        return Response(
            {
                "error": "Parent profile not found for this user."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    try:
        data = request.data.copy()
        data["parent"] = parent.id

        booking = create_booking(data)

        return Response(
            {
                "message": "Booking created successfully.",
                "booking_id": booking.id,
                "parent": booking.parent_id,
                "lsa": booking.lsa_id,
                "start_time": booking.start_time,
                "end_time": booking.end_time,
                "status": booking.status
            },
            status=status.HTTP_201_CREATED
        )

    except ValueError as error:
        return Response(
            {
                "error": str(error)
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    except Exception as error:
        return Response(
            {
                "error": str(error)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def my_bookings_view(request):
    parent = get_or_create_parent_profile(request.user)

    if parent is None:
        return Response(
            {
                "error": "Parent profile not found for this user."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    bookings = Booking_Request.objects.filter(
        parent=parent
    ).order_by("-created_at")

    serializer = BookingSerializer(
        bookings,
        many=True
    )

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def calculate_payment_view(request):
    booking_id = request.query_params.get("booking_id")

    if not booking_id:
        return Response(
            {
                "error": "Booking ID is required."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    parent = get_or_create_parent_profile(request.user)

    if parent is None:
        return Response(
            {
                "error": "Parent profile not found for this user."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    try:
        booking = Booking_Request.objects.select_related(
            "lsa"
        ).get(
            id=booking_id,
            parent=parent
        )
    except Booking_Request.DoesNotExist:
        return Response(
            {
                "error": "Booking not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    try:
        amount = calculate_payment_amount(
            booking.id
        )

        duration_seconds = (
            booking.end_time - booking.start_time
        ).total_seconds()

        duration_hours = (
            Decimal(str(duration_seconds)) /
            Decimal("3600")
        )

        hourly_rate = Decimal(
            str(booking.lsa.hourly_rate)
        )

        return Response(
            {
                "booking_id": booking.id,
                "lsa_id": booking.lsa_id,
                "hourly_rate": str(hourly_rate),
                "duration_hours": str(duration_hours),
                "amount": str(amount),
                "currency": "INR",
                "status": booking.status
            },
            status=status.HTTP_200_OK
        )

    except ValueError as error:
        return Response(
            {
                "error": str(error)
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    except Exception as error:
        return Response(
            {
                "error": str(error)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def create_payment_view(request):
    booking_id = request.data.get("booking_id")

    if not booking_id:
        return Response(
            {
                "error": "Booking ID is required."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    parent = get_or_create_parent_profile(request.user)

    if parent is None:
        return Response(
            {
                "error": "Parent profile not found for this user."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    try:
        booking = Booking_Request.objects.get(
            id=booking_id,
            parent=parent
        )
    except Booking_Request.DoesNotExist:
        return Response(
            {
                "error": "Booking not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    try:
        payment = create_payment(
            booking.id
        )

        serializer = PaymentSerializer(
            payment
        )

        booking.refresh_from_db()

        return Response(
            {
                "message": "Payment completed successfully.",
                "payment": serializer.data,
                "booking_id": booking.id,
                "status": booking.status
            },
            status=status.HTTP_200_OK
        )

    except ValueError as error:
        return Response(
            {
                "error": str(error)
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    except Exception as error:
        return Response(
            {
                "error": str(error)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def delete_booking_view(request, booking_id):
    parent = get_or_create_parent_profile(request.user)

    if parent is None:
        return Response(
            {
                "error": "Parent profile not found for this user."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    try:
        booking = Booking_Request.objects.get(
            id=booking_id,
            parent=parent
        )
    except Booking_Request.DoesNotExist:
        return Response(
            {
                "error": "Booking not found."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    if booking.status != "CONFIRMED":
        return Response(
            {
                "error": "Only confirmed bookings can be deleted."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    booking.delete()

    return Response(
        {
            "message": "Booking deleted successfully.",
            "booking_id": booking_id
        },
        status=status.HTTP_200_OK
    )