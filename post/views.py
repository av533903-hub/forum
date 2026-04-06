import datetime
from django.shortcuts import render, get_object_or_404
from django.template import loader
from django.http import HttpResponse
from django.http import Http404, HttpResponseRedirect
from django.shortcuts import redirect
from django.urls import reverse
from .models import Post, Comment
from user.models import Profile
from .forms import PostCreateForm, CommentCreateForm
def index(request):
    latest_post_list = Post.objects.order_by("-pub_date")[:100]
    context = {"latest_post_list": latest_post_list}
    return render(request, "post/index.html", context)
def detail(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    author = post.author
    profile = get_object_or_404(Profile, user=author)
    context = {}
    context['authorpfp']=profile.pfp.url
    comments=[]
    for i in post.comments.all():
        prof=get_object_or_404(Profile, user=i.author)
        pfp=prof.pfp.url
        comments.append([i, pfp])
    context['comments'] = comments
    context['form']= CommentCreateForm()
    context['post']= post
    return render(request, "post/detail.html", context)
def comment(request, post_id):
    return render(request, "post/comment.html", {"post_id": post_id})
def commented(request, post_id):
    if not request.user.is_authenticated:
        return redirect('%s?next=%s' % ("/login", request.path))
    comment_text = request.GET["comment_text"]
    if(comment_text == ""): return redirect("/post/"+str(post_id)+"/")
    author = request.user
    comment = Comment.objects.create(author = author, comment_text = comment_text, post = get_object_or_404(Post, pk=post_id))
    #return redirect('%s?next=%s' % ("/post/"+str(post_id)+"/", request.path))
    return redirect("/post/"+str(post_id)+"/")
def create(request):
    if(not(request.user.is_authenticated)):
        return redirect("/login", request.path)
    context ={}
    context['form']= PostCreateForm()
    return render(request, "post/create.html", context)
def created(request):
    if not request.user.is_authenticated:
        return redirect('%s?next=%s' % ("/login", request.path))
    post_text = request.GET["post_text"]
    post_header = request.GET["post_header"]
    author = request.user
    post = Post.objects.create(author = author, post_text = post_text, post_header = post_header)
    return redirect('%s?next=%s' % ("/post", request.path))
