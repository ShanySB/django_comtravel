from django import forms
from .models import Profile


class ProfileForm(forms.ModelForm):
    """
    Allow registered users to update permitted profile information.
    """

    class Meta:
        model = Profile
        fields = ['avatar', 'bio', 'location']

        widgets = {
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
            }),
        }
