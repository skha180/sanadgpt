from django.contrib import admin
from .models import KnowledgeSource
@admin.register(KnowledgeSource)
class KnowledgeSourceAdmin(admin.ModelAdmin): list_display=('title','author','source_type','review_status','owner','created_at'); list_filter=('source_type','review_status','language'); search_fields=('title','author','description')
