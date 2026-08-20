from django.db import models

class Episode(models.Model):
    title = models.CharField(max_length=50, blank=False)
    description = models.CharField(max_length=500, blank=False, null=True)