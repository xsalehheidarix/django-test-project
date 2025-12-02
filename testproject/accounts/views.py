from django.shortcuts import render, redirect
from .form import *
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def user_register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            exist_user = User.objects.filter(username=cd['username']).exists()
            if exist_user:
                messages.error(request, 'این نام کاربری وجود دارد')
            else:
                # استفاده از create_user که رمز عبور را هش می‌کند
                user = User.objects.create_user(username = cd['username'], email = cd['email'], password = cd['password'])
                login(request, user)
                messages.success(request, 'کاربر با موفقیت ساخته شد')
                return redirect('post_page')
    else:
        form = UserRegisterForm()

    return render(request, 'register_page.html', {'form':form})

def user_login(request):
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(request, username=cd['username'], password=cd['password'])
            if user is not None:
                login(request, user)
                messages.success(request, 'با موفقیت وارد شدید')
                return redirect('post_page')
            else:
                messages.error(request, 'نام کاربری یافت نشد، یا رمز عبور مطابقت ندارد')
                return redirect('user_login')
    else:
        form = UserLoginForm()
    return render(request, 'login_page.html', {'form':form})

@login_required
def user_logout(request):
    logout(request)
    messages.success(request, 'خارج شدید')
    return redirect('post_page')

@login_required
def follow(request):
    pass