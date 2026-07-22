from django.core.management.base import BaseCommand, CommandError
from story_planner.models import *

class Command(BaseCommand):

    def handle(self, *args, **options):
        User.objects.filter(is_staff=False).delete()
        print(f'User count: {User.objects.count()}')
        Note.objects.all().delete()
        print(f'Note count: {Note.objects.count()}')