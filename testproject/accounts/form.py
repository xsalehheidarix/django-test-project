from django import forms

class UserRegisterForm(forms.Form):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class':'i1'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class':'i1'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class':'i1'})
    )

class UserLoginForm(forms.Form):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class':'i1'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class':'i1'})
    )