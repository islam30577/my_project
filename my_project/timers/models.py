from django.db import models
from django.utils import timezone

class Timer(models.Model):
    task = models.ForeignKey('tasks.Task', on_delete=models.CASCADE, related_name='timers')
    start_time = models.DateTimeField(default=timezone.now)
    end_time = models.DateTimeField(null=True, blank=True)
    duration = models.DurationField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if self.end_time and not self.duration:
            self.duration = self.end_time - self.start_time
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Timer for {self.task.title}"
