from django import forms
from .models import ResearchQuestion
class ResearchQuestionForm(forms.ModelForm):
    class Meta:
        model=ResearchQuestion
        fields=('question','language','domain')
        widgets={'question':forms.Textarea(attrs={'rows':5,'placeholder':'Write your research question clearly…'})}
