from django import forms
from .models import *

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['titel', 'caption', 'image']
        widgets = {
            'titel': forms.TextInput(attrs={'class':'i1'}),
            'caption': forms.Textarea(attrs={'class':'i3'}),
            'image': forms.FileInput()
        }

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['image', 'bio']
        widgets = {
            'image': forms.FileInput(),
            'bio': forms.Textarea()
        }