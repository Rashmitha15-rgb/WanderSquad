from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.groups.models import TravelGroup
from .models import ChatMessage


@login_required
def post_message(request, pk):
    group = get_object_or_404(TravelGroup, pk=pk)
    is_owner  = group.created_by == request.user
    my_status = group.get_member_status(request.user)
    can_chat  = is_owner or my_status == 'approved' or not group.is_private

    if not can_chat:
        messages.error(request, 'You do not have permission to post in this group.')
    elif request.method == 'POST':
        text = request.POST.get('message', '').strip()
        if text:
            ChatMessage.objects.create(group=group, user=request.user, message=text)
    return redirect('group_detail', pk=pk)
