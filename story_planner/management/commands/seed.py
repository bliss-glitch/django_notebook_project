from django.core.management.base import BaseCommand, CommandError
from story_planner.models import User
import urllib.request
import ssl

# Disable SSL certificate verification for development/seeding
ssl._create_default_https_context = ssl._create_unverified_context


user_fixtures = [
    {'username': '@johndoe', 'email': 'john.doe@example.org', 'first_name': 'John', 'last_name': 'Doe'},
    {'username': '@janedoe', 'email': 'jane.doe@example.org', 'first_name': 'Jane', 'last_name': 'Doe'},
    {'username': '@charlie', 'email': 'charlie.johnson@example.org', 'first_name': 'Charlie', 'last_name': 'Johnson'},
]

class Command(BaseCommand):

    def handle(self, *args, **options):

        self.create_admin_user()

    def create_admin_user(self):
        """Create superuser for admin panel access."""
        try:
            admin_user, created = User.objects.get_or_create(
                username='admin',
                defaults={
                    'email': 'admin@recipify.com',
                    'first_name': 'Admin',
                    'last_name': 'User',
                    'is_staff': True,
                    'is_superuser': True,
                }
            )
            if created:
                admin_user.set_password('admin123')
                admin_user.save()
                print('✓ Superuser created: admin / admin123')
            else:
                print('✓ Superuser already exists: admin')
        except Exception as e:
            print(f'! Failed to create superuser: {e}')