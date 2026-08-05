from django.db import models
from django.conf import settings

class Note(models.Model):
    index = models.IntegerField(null=True, blank=True)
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

    def save_with_order(self, *args, **kwargs):
        user_notes = Note.objects.filter(author=self.author)
        self.index = max(user_notes.values_list('index', flat=True))+1 if user_notes.count() > 0 else 1
        super(Note, self).save(*args, **kwargs)
        

    def swap_index_with(self, other_index):
        other_note = Note.objects.filter(author=self.author).get(index=other_index)
        temp = self.index
        self.index = 0 #set first index to a free value
        super(Note, self).save(update_fields=['index'])
        other_note.index = temp #set other index to this note's old value
        other_note.save(update_fields=['index'])
        self.index = other_index #set this index to the other's old value
        super(Note, self).save(update_fields=['index'])

    class Meta:
        unique_together = (('author', 'index'))