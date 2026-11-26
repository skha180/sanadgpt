from django.conf import settings
from django.db import models
class KnowledgeSource(models.Model):
    SOURCE_TYPES=[('quran','Qur’an'),('hadith','Hadith'),('book','Book / Commentary'),('fatwa','Fatwa'),('research','Academic research'),('other','Other')]
    REVIEW_STATES=[('unreviewed','Unreviewed'),('in_review','In review'),('verified','Verified'),('rejected','Rejected')]
    owner=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='knowledge_sources')
    title=models.CharField(max_length=240)
    author=models.CharField(max_length=180,blank=True)
    source_type=models.CharField(max_length=20,choices=SOURCE_TYPES,default='book')
    language=models.CharField(max_length=40,default='Arabic')
    publisher=models.CharField(max_length=180,blank=True)
    edition=models.CharField(max_length=120,blank=True)
    publication_year=models.PositiveSmallIntegerField(null=True,blank=True)
    rights_basis=models.CharField(max_length=240,blank=True,help_text='e.g. public domain, permission, licensed access')
    description=models.TextField(blank=True)
    file=models.FileField(upload_to='knowledge_sources/',blank=True,null=True)
    external_url=models.URLField(blank=True)
    review_status=models.CharField(max_length=20,choices=REVIEW_STATES,default='unreviewed')
    is_public=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta: ordering=['-created_at']
    def __str__(self): return self.title
