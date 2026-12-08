
from django import forms
from .models import Movie


class MovieForm(forms.ModelForm):

    class Meta:
        model = Movie

        fields = [
            'title',
            'genre',
            'release_year',
            'is_watched',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter movie name'
            }),

            'genre': forms.Select(attrs={
                'class': 'form-control'
            }),

            'release_year': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter release year'
            }),

            'is_watched': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
