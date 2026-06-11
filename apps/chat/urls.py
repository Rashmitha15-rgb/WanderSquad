from django.urls import path
from . import views

urlpatterns = [
    path('<int:pk>/post/', views.post_message, name='post_message'),
]
