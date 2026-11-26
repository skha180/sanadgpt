from django.conf import settings
from django.db import models
class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    institution = models.CharField(max_length=160, blank=True)
    research_interests = models.CharField(max_length=250, blank=True)
    preferred_language = models.CharField(max_length=12, choices=[('en','English'),('ar','Arabic'),('ha','Hausa')], default='en')
    email_updates = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'{self.user.username} profile'
