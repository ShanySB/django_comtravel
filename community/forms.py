from django import forms
from .models import TravelTip


class TravelTipForm(forms.ModelForm):
    """Allow registered users to submit travel tips."""

    class Meta:
        model = TravelTip
        fields = ['destination', 'place', 'title', 'body']

        labels = {
            'body': 'Travel Tip',
        }

        widgets = {
            'destination': forms.Select(attrs={
                'class': 'form-select'
            }),
            'place': forms.Select(attrs={
                'class': 'form-select'
            }),
            'title': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'body': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5
            }),
        }

    def clean(self):
        cleaned_data = super().clean()
        destination = cleaned_data.get('destination')
        place = cleaned_data.get('place')

        if destination and place:
            if place.destination_id != destination.id:
                self.add_error(
                    'place',
                    'The selected place must belong to '
                    'the selected destination.'
                )

        return cleaned_data


class TravelTipEditForm(forms.ModelForm):
    """
    Allow registered users to update the title
    and content of their own travel tips.
    """

    class Meta:
        model = TravelTip
        fields = ['title', 'body']

        labels = {
            'body': 'Travel Tip',
        }

        widgets = {
            'title': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'body': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 5}
            ),
        }
