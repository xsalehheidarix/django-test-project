from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import *
from post.models import *
from post.forms import *

@login_required
def new_comment(request, post_id):
    post = Post.objects.get(id=post_id)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.author = request.user
            comment.post = post
            comment.save()
            return redirect('post_page')
    form = CommentForm()
    return render(request, 'new_comment.html', {'form':form})

@login_required
def post_like(request, post_id):
    post = Post.objects.get(id=post_id)
    like_existing = Like.objects.filter(post=post, author=request.user).first()
    if like_existing:
        like_existing.delete()
    else:
        Like.objects.create(post=post, author=request.user)
    return redirect('post_page')