from django.db import models

class Note(models.Model):
    title = models.CharField(max_length=50, blank=True)
    body = models.CharField(max_length=500, blank=False, null=False)

    def __str__(self):
        return f"{self.title} \n {self.body}"
