from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=150, required=False)
    last_name = forms.CharField(max_length=150, required=False)
    class Meta:
        model=User
        fields=('username','first_name','last_name','email','password1','password2')
    def clean_email(self):
        email=self.cleaned_data['email'].lower()
        if User.objects.filter(email__iexact=email).exists(): raise forms.ValidationError('An account with this email already exists.')
        return email
    def save(self, commit=True):
        user=super().save(commit=False); user.email=self.cleaned_data['email']; user.first_name=self.cleaned_data.get('first_name',''); user.last_name=self.cleaned_data.get('last_name','')
        if commit: user.save()
        return user
class ProfileForm(forms.ModelForm):
    first_name=forms.CharField(max_length=150, required=False)
    last_name=forms.CharField(max_length=150, required=False)
    email=forms.EmailField()
    class Meta:
        model=Profile
        fields=('institution','research_interests','preferred_language','email_updates')
    def __init__(self,*args,**kwargs):
        self.user=kwargs.pop('user'); super().__init__(*args,**kwargs)
        self.fields['first_name'].initial=self.user.first_name; self.fields['last_name'].initial=self.user.last_name; self.fields['email'].initial=self.user.email
    def save(self,commit=True):
        profile=super().save(commit=False); self.user.first_name=self.cleaned_data['first_name']; self.user.last_name=self.cleaned_data['last_name']; self.user.email=self.cleaned_data['email']
        if commit: self.user.save(); profile.save()
        return profile
