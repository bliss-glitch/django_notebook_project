from django.db import models
from django.conf import settings

class Note(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='story_planner',
        blank=True,
        null=True
    )
    title = models.CharField(max_length=50, blank=True)
    body = models.CharField(max_length=500, blank=False, null=False)
    next_note = models.OneToOneField(
        'self',
        on_delete=models.RESTRICT,
        related_name='story_planner',
        blank=True,
        null=True,
    )

    def __str__(self):
        return f"{self.title} \n {self.body}"
