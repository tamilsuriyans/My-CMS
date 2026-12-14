from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post, Category
from .forms import PostForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def home(request):
    posts = Post.objects.all().order_by('-created_at')
    query = request.GET.get('q')
    if query:
        posts = posts.filter(title__icontains=query)
    return render(request, 'blog/home.html', {'posts': posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/detail.html', {'post': post})
@login_required
def create_post(request):
    if not request.user.is_superuser:
        return redirect('home')
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'blog/form.html', {'form': form, 'title': 'Add New Post'})
@login_required
def edit_post(request, pk):
    if not request.user.is_superuser:
        return redirect('home')
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/form.html', {'form': form, 'title': 'Edit Post'})
@login_required
def delete_post(request, pk):
    if not request.user.is_superuser:
        return redirect('home')
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        post.delete()
        return redirect('home')
    return render(request, 'blog/delete.html', {'post': post})
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'blog/signup.html', {'form': form})