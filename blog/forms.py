from django import forms
from .models import Principal

class PrincipalForm(forms.ModelForm):
    class Meta:
        model = Principal
        fields = ["fabricante", "modelo", "año", "imagen"]
