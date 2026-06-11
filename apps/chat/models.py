from django.db import models
from django.conf import settings
from apps.groups.models import TravelGroup

class ChatMessage(models.Model):
    group   = models.ForeignKey(TravelGroup, on_delete=models.CASCADE, related_name='messages')
    user    = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['sent_at']

    def __str__(self):
        return f"{self.user} in {self.group}: {self.message[:40]}"
