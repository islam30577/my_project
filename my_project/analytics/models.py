from django.db import models
from django.conf import settings
from django.utils import timezone
import datetime

class Analytics(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='analytics')
    date = models.DateField(default=timezone.now)
    total_time = models.DurationField(default=datetime.timedelta)

    def update_total_time(self):
        # Импорт Timer только внутри метода
        Timer = models.apps.apps.get_model('timers', 'Timer')
        timers = Timer.objects.filter(
            task__user=self.user,
            start_time__date=self.date,
            duration__isnull=False
        )
        total = sum([t.duration for t in timers], datetime.timedelta())
        self.total_time = total
        self.save()

    def __str__(self):
        return f"{self.user.username} - {self.date} - {self.total_time}"

    def __str__(self):
        return f"{getattr(self.user, 'username', str(self.user))} - {self.date} - {self.total_time}"
