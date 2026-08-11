from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from bookings.models import Parent, LSA_Profile


class Command(BaseCommand):
    help = "Create Django users for existing Parent and LSA profiles"

    def handle(self, *args, **kwargs):
        for parent in Parent.objects.filter(user__isnull=True):
            username = parent.email.split("@")[0][:150]

            if User.objects.filter(username=username).exists():
                username = f"parent_{parent.id}"

            user = User.objects.create_user(
                username=username,
                email=parent.email,
                password="ChangeMe@123",
                first_name=parent.name,
            )

            parent.user = user
            parent.save()

            self.stdout.write(
                self.style.SUCCESS(
                    f"Parent user created: {username}"
                )
            )

        for lsa in LSA_Profile.objects.filter(user__isnull=True):
            username = lsa.email.split("@")[0][:150]

            if User.objects.filter(username=username).exists():
                username = f"lsa_{lsa.id}"

            user = User.objects.create_user(
                username=username,
                email=lsa.email,
                password="ChangeMe@123",
                first_name=lsa.name,
            )

            lsa.user = user
            lsa.save()

            self.stdout.write(
                self.style.SUCCESS(
                    f"LSA user created: {username}"
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Existing profile users created successfully."
            )
        )