from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from tasks.models import Task  # replace with your app name

class Command(BaseCommand):
    help = "Check tasks older than 1 week and incomplete, dispatch warning"

    def handle(self, *args, **kwargs):
        one_week_ago = timezone.now() - timedelta(days=7)
        print(f"Checking for incomplete tasks created before {one_week_ago}...")
        incomplete_tasks = Task.objects.filter(created_at__lte=one_week_ago, completed=False)

        if not incomplete_tasks.exists():
            self.stdout.write(self.style.SUCCESS("No incomplete tasks older than 1 week."))
            return

        self.stdout.write(self.style.WARNING(f"Found {incomplete_tasks.count()} incomplete tasks older than 1 week:"))
        for task in incomplete_tasks:
            # Simulate dispatching warning
            self.stdout.write(f"⚠️ Task ID {task.id}: '{task.title}' created at {task.created_at} is still incomplete.")