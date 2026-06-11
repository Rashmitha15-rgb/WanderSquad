from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import TravelGroup, GroupMembership
from .forms import GroupForm
from apps.chat.models import ChatMessage


@login_required
def group_list(request):
    q    = request.GET.get('q', '')
    gtype = request.GET.get('type', '')
    groups = TravelGroup.objects.all().order_by('-created_at')
    if q:
        groups = groups.filter(Q(name__icontains=q) | Q(destination__icontains=q))
    if gtype:
        groups = groups.filter(group_type=gtype)
    # Annotate membership status for current user
    for g in groups:
        g.my_status = g.get_member_status(request.user)
        g.is_owner  = g.created_by == request.user
    return render(request, 'groups/group_list.html', {
        'groups': groups,
        'q': q,
        'selected_type': gtype,
        'group_types': TravelGroup.GROUP_TYPES,
    })


@login_required
def group_detail(request, pk):
    group    = get_object_or_404(TravelGroup, pk=pk)
    is_owner = group.created_by == request.user
    my_status = group.get_member_status(request.user)
    can_chat = is_owner or my_status == 'approved' or not group.is_private

    members = GroupMembership.objects.filter(
        group=group, status='approved'
    ).select_related('user')

    messages_qs = None
    if can_chat:
        messages_qs = ChatMessage.objects.filter(group=group).select_related('user').order_by('sent_at')

    pending = None
    if is_owner:
        pending = GroupMembership.objects.filter(group=group, status='pending').select_related('user')

    return render(request, 'groups/group_detail.html', {
        'group': group,
        'is_owner': is_owner,
        'my_status': my_status,
        'can_chat': can_chat,
        'members': members,
        'chat_messages': messages_qs,
        'pending': pending,
    })


@login_required
def group_create(request):
    form = GroupForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        group = form.save(commit=False)
        group.created_by = request.user
        group.save()
        # Auto-approve the creator
        GroupMembership.objects.create(group=group, user=request.user, status='approved')
        messages.success(request, f'Group "{group.name}" created!')
        return redirect('group_detail', pk=group.pk)
    return render(request, 'groups/group_form.html', {'form': form, 'action': 'Create'})


@login_required
def group_edit(request, pk):
    group = get_object_or_404(TravelGroup, pk=pk, created_by=request.user)
    form  = GroupForm(request.POST or None, request.FILES or None, instance=group)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Group updated.')
        return redirect('group_detail', pk=group.pk)
    return render(request, 'groups/group_form.html', {'form': form, 'action': 'Edit', 'group': group})


@login_required
def request_join(request, pk):
    group = get_object_or_404(TravelGroup, pk=pk)
    if group.created_by == request.user:
        messages.warning(request, "You're the owner of this group.")
        return redirect('group_detail', pk=pk)
    existing = group.get_member_status(request.user)
    if existing:
        messages.info(request, f'Your request status: {existing}')
    else:
        GroupMembership.objects.create(group=group, user=request.user)
        messages.success(request, 'Join request sent!')
    return redirect('group_detail', pk=pk)


@login_required
def manage_member(request, pk, user_id):
    group = get_object_or_404(TravelGroup, pk=pk, created_by=request.user)
    membership = get_object_or_404(GroupMembership, group=group, user_id=user_id)
    new_status = request.POST.get('status')
    if new_status in ['approved', 'rejected', 'blocked', 'pending']:
        membership.status = new_status
        membership.save()
        messages.success(request, f'Member status updated to {new_status}.')
    return redirect('group_detail', pk=pk)


@login_required
def my_groups(request):
    owned  = TravelGroup.objects.filter(created_by=request.user).order_by('-created_at')
    joined = TravelGroup.objects.filter(
        memberships__user=request.user, memberships__status='approved'
    ).exclude(created_by=request.user).order_by('-created_at')
    pending = TravelGroup.objects.filter(
        memberships__user=request.user, memberships__status='pending'
    ).order_by('-created_at')
    return render(request, 'groups/my_groups.html', {
        'owned': owned, 'joined': joined, 'pending': pending
    })
