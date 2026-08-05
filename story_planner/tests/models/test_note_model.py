from django.test import TestCase
from django.core.exceptions import ValidationError
from story_planner.models import Note, User

class NoteTestCase(TestCase):
    def setUp(self):
        self.author = User.objects.create_user(
            username='@johndoe', 
            email='john.doe@example.org',
            first_name='John',
            last_name='Doe',
            password='Password123'
        )
        title = "A Great Idea"
        body = "I think that the first note should be a truly poignant one."
        next_note = None
        self.note = Note(author=self.author, title=title, body=body, next_note=next_note)

    def test_valid_note_is_valid(self):
        try:
            self.note.full_clean()
        except ValidationError:
            self.fail("Default test note should be deemed valid.")