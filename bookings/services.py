from decimal import Decimal
from django.db import transaction

from .models import Booking_Request, Payment


def create_booking(data):
    parent_id = data.get("parent")
    lsa_id = data.get("lsa")
    start_time = data.get("start_time")
    end_time = data.get("end_time")

    if not parent_id:
        raise ValueError("Parent is required.")

    if not lsa_id:
        raise ValueError("LSA is required.")

    if not start_time or not end_time:
        raise ValueError("Start time and end time are required.")

    if start_time >= end_time:
        raise ValueError("End time must be after start time.")

    overlapping = Booking_Request.objects.filter(
        lsa_id=lsa_id,
        start_time__lt=end_time,
        end_time__gt=start_time,
    )

    if overlapping.exists():
        raise ValueError(
            "LSA is already booked during this time."
        )

    booking = Booking_Request.objects.create(
        parent_id=parent_id,
        lsa_id=lsa_id,
        start_time=start_time,
        end_time=end_time,
        status="PENDING",
    )

    return booking


def calculate_payment_amount(booking_id):
    try:
        booking = Booking_Request.objects.select_related(
            "lsa"
        ).get(id=booking_id)
    except Booking_Request.DoesNotExist:
        raise ValueError("Booking not found.")

    if booking.status == "CANCELLED":
        raise ValueError(
            "Cancelled bookings cannot be paid."
        )

    duration_seconds = (
        booking.end_time - booking.start_time
    ).total_seconds()

    if duration_seconds <= 0:
        raise ValueError(
            "Invalid booking duration."
        )

    duration_hours = (
        Decimal(str(duration_seconds))
        / Decimal("3600")
    )

    hourly_rate = Decimal(
        str(booking.lsa.hourly_rate)
    )

    amount = hourly_rate * duration_hours

    return amount.quantize(
        Decimal("0.01")
    )


@transaction.atomic
def create_payment(booking_id):
    try:
        booking = Booking_Request.objects.select_related(
            "lsa"
        ).get(id=booking_id)
    except Booking_Request.DoesNotExist:
        raise ValueError("Booking not found.")

    if booking.status == "CANCELLED":
        raise ValueError(
            "Cancelled bookings cannot be paid."
        )

    amount = calculate_payment_amount(
        booking.id
    )

    payment, created = Payment.objects.get_or_create(
        booking=booking,
        defaults={
            "amount": amount,
            "status": "SUCCESS",
            "transaction_id": f"TXN-{booking.id}",
        },
    )

    if not created:

        if payment.status == "SUCCESS":
            booking.status = "CONFIRMED"

            booking.save(
                update_fields=["status"]
            )

            return payment

        payment.amount = amount
        payment.status = "SUCCESS"

        if not payment.transaction_id:
            payment.transaction_id = (
                f"TXN-{booking.id}"
            )

        payment.save()

    booking.status = "CONFIRMED"

    booking.save(
        update_fields=["status"]
    )

    return payment