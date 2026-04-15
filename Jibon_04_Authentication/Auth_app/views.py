from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import RegisterForm, LoginForm, ProfileForm, CustomPasswordChangeForm
from .models import ProfileModel


def register_view(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        ProfileModel.objects.create(user=user)
        return redirect('login')
    return render(request, 'myapp/Auth/register.html', {'form': form})


def login_view(request):
    form = LoginForm(request, data=request.POST or None)
    if form.is_valid():
        login(request, form.get_user())
        return redirect('profile')
    return render(request, 'myapp/Auth/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def profile_view(request):
    profile, created = ProfileModel.objects.get_or_create(user=request.user)
    return render(request, 'myapp/Auth/profile.html', {'profile': profile})


@login_required
def edit_profile(request):
    profile, created = ProfileModel.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile)

    if form.is_valid():
        form.save()
        return redirect('profile')

    return render(request, 'myapp/master/master_form.html', {
        'form': form,
        'Title': 'Edit Profile',
        'submit_btn': 'Update'
    })


@login_required
def change_password_view(request):
    form = CustomPasswordChangeForm(user=request.user, data=request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('login')

    return render(request, 'myapp/master/master_form.html', {
        'form': form,
        'Title': 'Change Password',
        'submit_btn': 'Update Password'
    })
