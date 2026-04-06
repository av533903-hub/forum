
import datetime
from django.shortcuts import render, get_object_or_404
from django.template import loader
from django.http import HttpResponse
from django.http import Http404, HttpResponseRedirect
from django.shortcuts import redirect
from django.urls import reverse
from django.http import Http404
from post.models import Post, Comment
from django.contrib.auth.models import User
from .models import Profile
from .forms import ProfileChangeForm
def index(request, user_id):
    context={}
    user = get_object_or_404(User, pk=user_id)
    context['username']=user.username
    profile = get_object_or_404(Profile, user=user)
#    if profile != Http404:
    context['pfp'] = profile.pfp.url
    context['bio'] = profile.bio
#    elif profile == django.http.Http404:
#       context['pfp'] = "/static/placeholder.jpg"
#       context['bio'] = ""
    posts = Post.objects.filter(author=user)
    context['posts'] = posts.order_by("-pub_date")
    comments = Comment.objects.filter(author=user)
    context['comments'] = comments.order_by("-pub_date")
    return render(request, "user/index.html", context)
def profile(request):
    if not(request.user.is_authenticated): return redirect(request, "/login")
    if(request.method == "GET"):
        context={}
        if not(request.user.is_authenticated): return redirect(request, '/login')
        user=get_object_or_404(User, pk=request.user.id)
        profile = get_object_or_404(Profile, user=user)
        context['curbio']=profile.bio
        context['curpfp']=profile.pfp.url
        context['form']=ProfileChangeForm(initial={'bio':context['curbio']})
        return render(request, "user/profile.html", context)
    if(request.method == "POST"):
        if not(request.user.is_authenticated): return redirect(request, '/login')
        user=get_object_or_404(User, pk=request.user.id)
        profile = get_object_or_404(Profile, user=user)
        form = ProfileChangeForm(request.POST, request.FILES, instance=profile)
        if(request.POST['bio']):
        #if form.is_valid():
            form.save()
        #profile.bio=form.Meta.bio
        #profile.pfp=form.Meta.pfp
        #profile.save()
        return redirect("/user/profile")
#        return redirect("/user/profile")

