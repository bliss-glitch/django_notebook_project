from django.db import models
from story_planner.models import Note

class Scene(models.Model):
    title = models.CharField(max_length=50, null=True, blank=False)
    description = models.CharField(max_length=500, blank=False, null=True)
    script = models.CharField(null=True, blank=True)

    def __str__(self):
        return f"Scene '{self.title}': \n {self.description}"