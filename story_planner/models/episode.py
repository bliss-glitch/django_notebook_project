from django.db import models

class Episode(models.Model):
    title = models.CharField(max_length=50, blank=False)
    description = models.TextField(max_length=255, blank=False, null=True)