from django.conf import settings
from django.db import models
class ResearchQuestion(models.Model):
    STATUS=[('awaiting_engine','Awaiting engine integration'),('reviewed','Reviewed'),('archived','Archived')]
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='research_questions')
    question=models.TextField()
    language=models.CharField(max_length=20,default='English')
    domain=models.CharField(max_length=80,blank=True)
    status=models.CharField(max_length=24,choices=STATUS,default='awaiting_engine')
    engine_response=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=['-created_at']
    def __str__(self): return self.question[:80]
