from django.db import models
from story_planner.models import Note

class Scene(models.Model):
    title = models.CharField(max_length=50, null=True, blank=False)
    description = models.TextField(max_length=255, blank=False, null=True)
    script = models.TextField(max_length=500,null=True, blank=True)

    def __str__(self):
        return f"Scene '{self.title}': \n {self.description}"