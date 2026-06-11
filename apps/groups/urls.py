from django.urls import path
from . import views

urlpatterns = [
    path('',                             views.group_list,    name='group_list'),
    path('create/',                      views.group_create,  name='group_create'),
    path('my/',                          views.my_groups,     name='my_groups'),
    path('<int:pk>/',                    views.group_detail,  name='group_detail'),
    path('<int:pk>/edit/',               views.group_edit,    name='group_edit'),
    path('<int:pk>/join/',               views.request_join,  name='request_join'),
    path('<int:pk>/member/<int:user_id>/manage/', views.manage_member, name='manage_member'),
]
