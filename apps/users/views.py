from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, LoginForm, ProfileForm
from apps.groups.models import TravelGroup, GroupMembership


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = RegisterForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, f'Welcome to WanderSquad, {user.first_name or user.username}!')
        return redirect('dashboard')
    return render(request, 'users/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect(request.GET.get('next', 'dashboard'))
    return render(request, 'users/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard_view(request):
    my_groups     = TravelGroup.objects.filter(created_by=request.user).order_by('-created_at')
    joined_groups = TravelGroup.objects.filter(
        memberships__user=request.user,
        memberships__status='approved'
    ).exclude(created_by=request.user).order_by('-created_at')
    pending_requests = GroupMembership.objects.filter(
        group__created_by=request.user, status='pending'
    ).select_related('user', 'group').count()
    return render(request, 'users/dashboard.html', {
        'my_groups': my_groups,
        'joined_groups': joined_groups,
        'pending_count': pending_requests,
    })


@login_required
def profile_view(request):
    form = ProfileForm(request.POST or None, request.FILES or None, instance=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Profile updated successfully.')
        return redirect('profile')
    return render(request, 'users/profile.html', {'form': form})
