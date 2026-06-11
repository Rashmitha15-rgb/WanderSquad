from django import forms
from .models import TravelGroup

class GroupForm(forms.ModelForm):
    class Meta:
        model  = TravelGroup
        fields = ['name', 'description', 'group_type', 'destination',
                  'departure', 'return_date', 'max_members', 'is_private', 'cover_image']
        widgets = {
            'departure':   forms.DateInput(attrs={'type': 'date'}),
            'return_date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }
