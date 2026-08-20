from django.db import models
from story_planner.models import Episode, Scene

class EpisodeScene(models.Model):
    episode = models.ForeignKey(
        Episode,
        on_delete=models.CASCADE,
        blank=False
    )
    scene = models.ForeignKey(
        Scene,
        on_delete=models.CASCADE,
        blank=False
    )
    scene_number = models.IntegerField(null=True, blank=True)

    def __str__(self):
        title_str = f": {self.scene.title}" if self.scene.title else ""
        return f"Scene {self.scene_number}{title_str}"

    class Meta:
        unique_together = (('episode', 'scene_number'))