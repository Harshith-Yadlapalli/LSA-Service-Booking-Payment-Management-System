from rest_framework import serializers

from .models import (
    Parent,
    LSA_Profile,
    Booking_Request,
    Payment,
)


class ParentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Parent
        fields = "__all__"


class LSASerializer(serializers.ModelSerializer):
    class Meta:
        model = LSA_Profile
        fields = "__all__"


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking_Request
        fields = "__all__"

    def validate(self, data):
        start_time = data.get("start_time")
        end_time = data.get("end_time")
        lsa = data.get("lsa")

        if start_time >= end_time:
            raise serializers.ValidationError(
                "End time must be after start time."
            )

        overlapping_bookings = Booking_Request.objects.filter(
            lsa=lsa,
            start_time__lt=end_time,
            end_time__gt=start_time,
        )

        if self.instance:
            overlapping_bookings = overlapping_bookings.exclude(
                id=self.instance.id
            )

        if overlapping_bookings.exists():
            raise serializers.ValidationError(
                "LSA is already booked during this time."
            )

        return data


class MyBookingSerializer(serializers.ModelSerializer):
    lsa_name = serializers.CharField(
        source="lsa.name",
        read_only=True
    )

    lsa_email = serializers.CharField(
        source="lsa.email",
        read_only=True
    )

    payment_status = serializers.SerializerMethodField()

    class Meta:
        model = Booking_Request
        fields = [
            "id",
            "lsa",
            "lsa_name",
            "lsa_email",
            "start_time",
            "end_time",
            "status",
            "created_at",
            "payment_status",
        ]

    def get_payment_status(self, obj):
        try:
            return obj.payment.status
        except Payment.DoesNotExist:
            return "NOT_CREATED"


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = [
            "id",
            "booking",
            "amount",
            "status",
            "transaction_id",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "amount",
            "status",
            "transaction_id",
            "created_at",
        ]