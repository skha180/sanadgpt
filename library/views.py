from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404,render,redirect
from .models import KnowledgeSource
from .forms import KnowledgeSourceForm
@login_required
def source_list(request):
    qs=KnowledgeSource.objects.filter(owner=request.user)
    q=request.GET.get('q','').strip(); kind=request.GET.get('type','')
    if q: qs=qs.filter(Q(title__icontains=q)|Q(author__icontains=q)|Q(description__icontains=q))
    if kind: qs=qs.filter(source_type=kind)
    return render(request,'library/list.html',{'sources':qs,'q':q,'kind':kind,'source_types':KnowledgeSource.SOURCE_TYPES})
@login_required
def source_create(request):
    form=KnowledgeSourceForm(request.POST or None,request.FILES or None)
    if request.method=='POST' and form.is_valid():
        item=form.save(commit=False); item.owner=request.user; item.save(); messages.success(request,'Source added to your library. It remains unverified until reviewed.'); return redirect('library_list')
    return render(request,'library/form.html',{'form':form,'heading':'Add a knowledge source'})
@login_required
def source_detail(request,pk):
    item=get_object_or_404(KnowledgeSource,pk=pk,owner=request.user)
    return render(request,'library/detail.html',{'item':item})
@login_required
def source_edit(request,pk):
    item=get_object_or_404(KnowledgeSource,pk=pk,owner=request.user); form=KnowledgeSourceForm(request.POST or None,request.FILES or None,instance=item)
    if request.method=='POST' and form.is_valid(): form.save(); messages.success(request,'Source updated.'); return redirect('source_detail',pk=item.pk)
    return render(request,'library/form.html',{'form':form,'heading':'Edit knowledge source'})
@login_required
def source_delete(request,pk):
    item=get_object_or_404(KnowledgeSource,pk=pk,owner=request.user)
    if request.method=='POST': item.delete(); messages.success(request,'Source deleted.'); return redirect('library_list')
    return render(request,'library/confirm_delete.html',{'item':item})
