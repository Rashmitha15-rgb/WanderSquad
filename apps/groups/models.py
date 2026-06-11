from django.db import models
from django.conf import settings

class TravelGroup(models.Model):
    GROUP_TYPES = [
        ('adventure', 'Adventure'),
        ('leisure', 'Leisure'),
        ('cultural', 'Cultural'),
        ('trekking', 'Trekking'),
        ('beach', 'Beach'),
        ('wildlife', 'Wildlife'),
        ('pilgrimage', 'Pilgrimage'),
        ('other', 'Other'),
    ]
    name        = models.CharField(max_length=120)
    description = models.TextField()
    group_type  = models.CharField(max_length=20, choices=GROUP_TYPES, default='other')
    destination = models.CharField(max_length=200)
    departure   = models.DateField()
    return_date = models.DateField()
    max_members = models.PositiveIntegerField(default=20)
    is_private  = models.BooleanField(default=False)
    cover_image = models.ImageField(upload_to='group_covers/', blank=True, null=True)
    created_by  = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        related_name='owned_groups'
    )
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    @property
    def member_count(self):
        return self.memberships.filter(status='approved').count()

    @property
    def is_full(self):
        return self.member_count >= self.max_members

    def get_member_status(self, user):
        try:
            return self.memberships.get(user=user).status
        except GroupMembership.DoesNotExist:
            return None


class GroupMembership(models.Model):
    STATUS_CHOICES = [
        ('pending',  'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('blocked',  'Blocked'),
    ]
    group     = models.ForeignKey(TravelGroup, on_delete=models.CASCADE, related_name='memberships')
    user      = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='memberships')
    status    = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    joined_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('group', 'user')

    def __str__(self):
        return f"{self.user} → {self.group} [{self.status}]"
