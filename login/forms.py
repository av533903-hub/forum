from django import forms
from django.forms import fields
class LoginForm(forms.Form):
    login = forms.CharField(max_length = 64)
    password = forms.CharField(widget=forms.PasswordInput())
class RegistrationForm(forms.Form):
    email = forms.CharField(max_length = 128)
    login = forms.CharField(max_length = 64)
    password = forms.CharField(widget=forms.PasswordInput())
