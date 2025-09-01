from django.shortcuts import render,redirect
from . models import Post
from django.contrib.auth.decorators import login_required
from . import forms
#from django.http import HttpResponse
# Create your views here.
def post_list(request):
    posts=Post.objects.all().order_by('-date')  # Fetch all posts from the database and order by the field date
    return render(request, 'posts/post_list.html',{'posts':posts})

def post_page(request, slug):
    #return HttpResponse(slug)
    post=Post.objects.get(slug=slug)  # Fetch all posts from the database and order by the field date
    return render(request, 'posts/post_page.html',{'post':post})

def homepage(request):
    return render(request, 'posts/home.html')

def about(request):
    return render(request, 'posts/about.html')

@login_required(login_url= "/users/login/")
def posts_new(request):
    if request.method == "POST":
        form = forms.CreatePost(request.POST, request.FILES)
        if form.is_valid():
            #save with user
            newpost = form.save(commit=False)
            newpost.author = request.user
            newpost.save()
            return redirect('posts:list')
    else:
        form = forms.CreatePost()
    return render(request, 'posts/post_new.html', {'form':form})
