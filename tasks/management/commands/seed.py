from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from tasks.models import Task
from django.utils import timezone
from datetime import timedelta

class Command(BaseCommand):
    help = "Seed database with test users and tasks"

    def handle(self, *args, **kwargs):
        # --- Create users ---
        user1, created = User.objects.get_or_create(username="user1")
        if created:
            user1.set_password("password1")
            user1.save()

        user2, created = User.objects.get_or_create(username="user2")
        if created:
            user2.set_password("password2")
            user2.save()

        now = timezone.now()

        # --- Tasks for user1 ---
        Task.objects.create(
            title="User1 Task 1",
            description="Incomplete task created today",
            completed=False,
            user=user1,
            created_at=now
        )

        Task.objects.create(
            title="User1 Task 2",
            description="Completed task created today",
            completed=True,
            user=user1,
            created_at=now
        )

        Task.objects.create(
            title="User1 Task 3",
            description="Incomplete task older than 8 days",
            completed=False,
            user=user1,
            created_at=now - timedelta(days=8)  # ✅ old task for cron testing
        )

        # --- Tasks for user2 ---
        Task.objects.create(
            title="User2 Task 1",
            description="Incomplete task created today",
            completed=False,
            user=user2,
            created_at=now
        )

        Task.objects.create(
            title="User2 Task 2",
            description="Incomplete task older than 10 days",
            completed=False,
            user=user2,
            created_at=now - timedelta(days=10)  # ✅ old task for cron testing
        )

        Task.objects.create(
            title="User2 Task 3",
            description="Completed task older than 15 days",
            completed=True,
            user=user2,
            created_at=now - timedelta(days=15)
        )

        self.stdout.write(self.style.SUCCESS("✅ Seed data inserted successfully!"))