from faker import Faker, providers
import random
from django.core.management.base import BaseCommand, CommandError
from story_planner.models import User, Note
import ssl

# Disable SSL certificate verification for development/seeding
ssl._create_default_https_context = ssl._create_unverified_context


user_fixtures = [
    {'username': '@johndoe', 'email': 'john.doe@example.org', 'first_name': 'John', 'last_name': 'Doe'},
    {'username': '@janedoe', 'email': 'jane.doe@example.org', 'first_name': 'Jane', 'last_name': 'Doe'},
    {'username': '@charlie', 'email': 'charlie.johnson@example.org', 'first_name': 'Charlie', 'last_name': 'Johnson'},
]

class Command(BaseCommand):
    """
    """

    USER_COUNT = 5
    NOTE_COUNT = 20

    DEFAULT_PASSWORD = 'Password123'
    help = 'Seeds the database with sample data'

    def __init__(self, *args, **kwargs):
        """Initialize the command with a locale-specific Faker instance."""
        super().__init__(*args, **kwargs)
        self.faker = Faker('en_GB')

    def handle(self, *args, **options):
        """
        """
        self.create_admin_user()
        self.create_users()
        self.users = User.objects.all()
        print(f'User count: {self.users.count()}')
        self.generate_random_notes()
        self.notes = Note.objects.all()
        print(f'Note count: {self.notes.count()}')

    #ADMIN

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

    #USERS

    def create_users(self):
        """
        """
        self.generate_user_fixtures()
        self.generate_random_users()

    def generate_user_fixtures(self):
        """Attempt to create each predefined fixture user."""
        for data in user_fixtures:
            self.try_create_user(data)

    def generate_random_users(self):
        """
        """
        user_count = User.objects.count()
        while  user_count < self.USER_COUNT:
            print(f"Seeding user {user_count}/{self.USER_COUNT}", end='\r')
            self.generate_user()
            user_count = User.objects.count()
        print("User seeding complete.      ")

    def generate_user(self):
        """
        """
        first_name = self.faker.first_name()
        last_name = self.faker.last_name()
        email = create_email(first_name, last_name)
        username = create_username(first_name, last_name)
        self.try_create_user({'username': username, 'email': email, 'first_name': first_name, 'last_name': last_name})

    def try_create_user(self, data):
        """
        """
        try:
            self.create_user(data)
        except:
            pass

    def create_user(self, data):
        """
        """
        User.objects.create_user(
            username=data['username'],
            email=data['email'],
            password=Command.DEFAULT_PASSWORD,
            first_name=data['first_name'],
            last_name=data['last_name'],
        )

    #NOTES

    def generate_random_notes(self):
        """
        """
        note_count = Note.objects.count()
        while  note_count < self.NOTE_COUNT:
            print(f"Seeding note {note_count}/{self.NOTE_COUNT}", end='\r')
            self.generate_note()
            note_count = Note.objects.count()
        print("Note seeding complete.      ")

    def generate_note(self):
        """
        """
        author = random.choice(self.users)
        title = self.faker.sentence(nb_words=4)
        body = self.faker.sentence(nb_words=40)
        #Should probably change this to only link next note 
        #to one of this user
        next_note = random.choice(list(Note.objects.all()) + [None, None]) if Note.objects.count() > 0 else None
        self.try_create_note({'title': title, 'body': body, 'author': author, 'next_note': next_note})

    def try_create_note(self, data):
        """
        """
        try:
            self.create_note(data)
        except Exception as e:
            pass
            #print(f'Failed to create note: {e}')

    def create_note(self, data):
        """
        """
        note = Note(
            author=data['author'],
            title=data['title'],
            body=data['body'],
            next_note=data['next_note']
        )
        note.save_with_order()



def create_username(first_name, last_name):
        """
        """
        return '@' + first_name.lower() + last_name.lower()

def create_email(first_name, last_name):
        """
        """
        return first_name.lower() + '.' + last_name.lower() + '@example.org'

