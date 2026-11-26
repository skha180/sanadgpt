from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.shortcuts import render, redirect
from .forms import RegisterForm, ProfileForm

def register(request):
    if request.user.is_authenticated: return redirect('dashboard')
    form=RegisterForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        user=form.save(); login(request,user); messages.success(request,'Your SANADGPT account is ready.'); return redirect('dashboard')
    return render(request,'accounts/register.html',{'form':form})

@login_required
def profile(request):
    form=ProfileForm(request.POST or None, instance=request.user.profile, user=request.user)
    if request.method=='POST' and form.is_valid(): form.save(); messages.success(request,'Profile updated successfully.'); return redirect('profile')
    return render(request,'accounts/profile.html',{'form':form})

@login_required
def settings_page(request):
    profile=request.user.profile
    if request.method=='POST':
        profile.email_updates=request.POST.get('email_updates')=='on'; profile.preferred_language=request.POST.get('preferred_language','en'); profile.save()
        messages.success(request,'Your preferences have been saved.'); return redirect('settings')
    return render(request,'accounts/settings.html',{'profile':profile})
