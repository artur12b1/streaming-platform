from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Komentarz, Ocena


class RejestrForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class ProfilForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class KomentarzForm(forms.ModelForm):
    class Meta:
        model = Komentarz
        fields = ['tresc']
        labels = {'tresc': ''}
        widgets = {
            'tresc': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Napisz komentarz...',
                'class': 'form-control',
            }),
        }


class OcenaForm(forms.ModelForm):
    class Meta:
        model = Ocena
        fields = ['wartosc']
        labels = {'wartosc': ''}
        widgets = {
            'wartosc': forms.Select(
                choices=[(i, f'{i}/10') for i in range(1, 11)],
                attrs={'class': 'form-select'},
            ),
        }