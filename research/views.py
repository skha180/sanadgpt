from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404,render,redirect
from .models import ResearchQuestion
from .forms import ResearchQuestionForm
@login_required
def ask(request):
    form=ResearchQuestionForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        record=form.save(commit=False); record.user=request.user; record.save()
        messages.info(request,'Your question has been saved. The retrieval and AI engine is not connected yet, so no fatwa or religious answer has been generated.')
        return redirect('question_detail',pk=record.pk)
    return render(request,'research/ask.html',{'form':form})
@login_required
def history(request):
    return render(request,'research/history.html',{'questions':ResearchQuestion.objects.filter(user=request.user)})
@login_required
def question_detail(request,pk):
    item=get_object_or_404(ResearchQuestion,pk=pk,user=request.user)
    return render(request,'research/detail.html',{'item':item})
@login_required
def question_delete(request,pk):
    item=get_object_or_404(ResearchQuestion,pk=pk,user=request.user)
    if request.method=='POST': item.delete(); messages.success(request,'Research record deleted.'); return redirect('research_history')
    return render(request,'research/confirm_delete.html',{'item':item})
