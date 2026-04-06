import string
import hashlib
import os
import mysql.connector
import gmpy2
from django.shortcuts import render, get_object_or_404
from django.template import loader
from django.http import HttpResponse
from django.http import Http404, HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth import authenticate, login
from django.shortcuts import redirect
from django.contrib.auth.models import User
from django.contrib.auth import logout
from .forms import LoginForm, RegistrationForm
from user.models import Profile

def index(request):
    context = {}
    context['form'] = LoginForm()
    if request.user.is_authenticated: return render(request, "login/succes.html")
    return render(request, "login/index.html", context)
def logging_in(request):
    username = request.GET["login"]
    password = request.GET["password"]
    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)
        # Redirect to a success page.
        return redirect("/login/succes")
    else:
        # Return an 'invalid login' error message.
        return redirect("/login/error")
def succes(request):
    return render(request, "login/succes.html")
def error(request):
    return render(request, "login/error.html")
def register(request):
    if request.user.is_authenticated: return render(request, "login/succes.html")
    context={}
    context['form']=RegistrationForm()
    return render(request, "login/register.html", context)
def registering(request):
    allowed = set(string.ascii_letters + string.digits + string.punctuation)
    try:
        email = request.GET["email"]
        username = request.GET["login"]
        password = request.GET["password"]
        if(len(username)>16 or len(password)>16 or len(email)>64 or not(set(email) <= allowed) or not(set(username) <= allowed) or not(set(password) <= allowed)):
            return redirect("/login/error")
        new_user=User.objects.create_user(username=username, email=email, password=password)
        Profile.objects.create(user=new_user, bio="", pfp="placeholder.jpg")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Redirect to a success page.
            return redirect("/login/succes")
        else:
            # Return an 'invalid login' error message.
            return redirect("/login/error")
    except:
        return redirect("/login/error")
def logout_view(request):
    logout(request)
    return redirect("/")
