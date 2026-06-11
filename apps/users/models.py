from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    TRAVEL_TYPES = [
        ('adventure', 'Adventure'),
        ('leisure', 'Leisure'),
        ('cultural', 'Cultural'),
        ('trekking', 'Trekking'),
        ('beach', 'Beach'),
        ('wildlife', 'Wildlife'),
        ('pilgrimage', 'Pilgrimage'),
        ('other', 'Other'),
    ]
    email       = models.EmailField(unique=True)
    phone       = models.CharField(max_length=15, blank=True)
    bio         = models.TextField(blank=True)
    avatar      = models.ImageField(upload_to='avatars/', blank=True, null=True)
    travel_type = models.CharField(max_length=20, choices=TRAVEL_TYPES, blank=True)
    location    = models.CharField(max_length=100, blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD  = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip() or self.username

    @property
    def avatar_url(self):
        if self.avatar:
            return self.avatar.url
        return None
