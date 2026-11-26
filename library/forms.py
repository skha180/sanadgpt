from django import forms
from .models import KnowledgeSource
from pathlib import Path
from django.core.exceptions import ValidationError
class KnowledgeSourceForm(forms.ModelForm):
    class Meta:
        model=KnowledgeSource
        fields=('title','author','source_type','language','publisher','edition','publication_year','rights_basis','description','file','external_url')
        widgets={'description':forms.Textarea(attrs={'rows':4})}
    def clean_file(self):
        uploaded = self.cleaned_data.get('file')
        if uploaded:
            if uploaded.size > 25 * 1024 * 1024:
                raise ValidationError('File size must not exceed 25 MB.')
            allowed = {'.pdf', '.txt', '.md', '.docx', '.epub'}
            if Path(uploaded.name).suffix.lower() not in allowed:
                raise ValidationError('Allowed file types: PDF, TXT, Markdown, DOCX and EPUB.')
        return uploaded
