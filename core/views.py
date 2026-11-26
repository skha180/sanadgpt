from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from library.models import KnowledgeSource
from research.models import ResearchQuestion

def home(request):
    if request.user.is_authenticated:
        from django.shortcuts import redirect
        return redirect('dashboard')
    return render(request, 'core/home.html')

@login_required
def dashboard(request):
    context = {
      'source_count': KnowledgeSource.objects.filter(owner=request.user).count(),
      'question_count': ResearchQuestion.objects.filter(user=request.user).count(),
      'recent_questions': ResearchQuestion.objects.filter(user=request.user)[:5],
      'recent_sources': KnowledgeSource.objects.filter(owner=request.user)[:4],
    }
    return render(request, 'core/dashboard.html', context)
