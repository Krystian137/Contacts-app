from django import forms
from .models import Contact, ContactStatus


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['first_name', 'last_name', 'email', 'phone_number', 'city', 'status']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Imie'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nazwisko'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@example.com'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+48 123 456 789'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Miasto'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class CSVUploadForm(forms.Form):
    csv_file = forms.FileField(
        label='Wybierz plik CSV',
        widget=forms.ClearableFileInput(attrs={'class': 'form-control'})
    )


class ContactSearchForm(forms.Form):
    search = forms.CharField(
        required=False,
        label='',
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-sm',
            'placeholder': 'Szukaj kontaktów...',
            'type': 'search',
            'aria-label': 'Search',
        })
    )