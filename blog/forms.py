from django import forms
from .models import Marca, Modelo, Auto

class MarcaForm(forms.ModelForm):
    class Meta:
        model = Marca
        fields = ['nombre']

class ModeloForm(forms.ModelForm):
    class Meta:
        model = Modelo
        fields = ['marca', 'nombre']

class AutoForm(forms.ModelForm):
    class Meta:
        model = Auto
        fields = ['modelo', 'año', 'descripcion']
