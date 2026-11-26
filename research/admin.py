from django.contrib import admin
from .models import ResearchQuestion

@admin.register(ResearchQuestion)
class ResearchQuestionAdmin(admin.ModelAdmin):
    list_display = ('user', 'question_preview', 'domain', 'status', 'created_at')
    list_filter = ('status', 'language', 'domain')
    search_fields = ('question', 'user__username')

    @admin.display(description='Question')
    def question_preview(self, obj):
        return obj.question[:90]
