from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from .models import *
from Interaction.models import *
from django.contrib.auth.models import User
from .forms import *

def post_page(request):
    all_user_list = User.objects.all()
    all_comment_list = Comment.objects.all()
    all_post_list = Post.objects.all()
    var = {
        'post_list': all_post_list,
        'comment_list': all_comment_list,
        'user_list': all_user_list,
    }
    return render(request, 'post_page.html', var)

@login_required
def post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'پست با موفقیت ساخته شد')
            return redirect('post_page')
    else:
        form = PostForm()
    return render(request, 'post.html', {'form':form})

@login_required
def delet(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.user == post.author:
        post.delete()
        messages.success(request, 'پست با موفقیت حذف شد')
        return redirect('post_page')
    else:
        messages.error(request, 'شما فقط میتوانید پست های خود را حذف کنید')
        return redirect('post_page')

@login_required
def update(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.user == post.author:
        if request.method == 'POST':
                form = PostForm(request.POST, request.FILES, instance=post)
                if form.is_valid():
                    form.save()
                    messages.success(request, 'پست با موفقیت آپدیت شد')
                    return redirect('post_page')
        else:
            form = PostForm(instance=post)
    else:
        messages.error(request, 'شما فقط میتوانید پست های خود را ویرایش کنید')
        return redirect('post_page') 
    
    return render(request, 'post.html', {'form':form})

@login_required
def profile(request):
    all_user_list = User.objects.all()
    all_comment_list = Comment.objects.all()
    personal_post_list = Post.objects.filter(author=request.user)
    profile = Profile.objects.filter(user=request.user).first()
    var = {
        'comment_list': all_comment_list,
        'user_list': all_user_list,
        'post_list': personal_post_list,
        'profile': profile,
    }
    return render(request, 'my_profile.html', var)

def profile_view(request, post_author):
    all_user_list = User.objects.all()
    user = User.objects.get(username=post_author)
    all_comment_list = Comment.objects.all()
    personal_post_list = Post.objects.filter(author=user)
    profile = Profile.objects.filter(user=user).first()
    var = {
        'comment_list': all_comment_list,
        'user_list': all_user_list,
        'post_list': personal_post_list,
        'user': user,
        'profile': profile,
    }
    return render(request, 'other_profile.html', var)

@login_required
def update_profile(request):
    profile, create = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'create_profile.html', {'form':form})