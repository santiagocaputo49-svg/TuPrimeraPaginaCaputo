from django.shortcuts import render, redirect, get_object_or_404
from .models import Marca, Modelo, Auto
from .forms import MarcaForm, ModeloForm, AutoForm
from django.db.models import Q

def index(request):
    return redirect('auto_list')

def marca_create(request):
    if request.method == 'POST':
        form = MarcaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('marca_create')
    else:
        form = MarcaForm()
    marcas = Marca.objects.all()
    return render(request, 'blog/marca_form.html', {'form': form, 'marcas': marcas})

def modelo_create(request):
    if request.method == 'POST':
        form = ModeloForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('modelo_create')
    else:
        form = ModeloForm()
    modelos = Modelo.objects.select_related('marca').all()
    return render(request, 'blog/modelo_form.html', {'form': form, 'modelos': modelos})

def auto_create(request):
    if request.method == 'POST':
        form = AutoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('auto_create')
    else:
        form = AutoForm()
    autos = Auto.objects.select_related('modelo','modelo__marca').all()
    return render(request, 'blog/auto_form.html', {'form': form, 'autos': autos})

def auto_list(request):
    query = request.GET.get('q', '')
    autos = Auto.objects.select_related('modelo','modelo__marca')
    if query:
        autos = autos.filter(
            Q(modelo__nombre__icontains=query) |
            Q(modelo__marca__nombre__icontains=query) |
            Q(descripcion__icontains=query) |
            Q(año__icontains=query)
        )
    autos = autos.order_by('-año')
    return render(request, 'blog/auto_list.html', {'autos': autos, 'query': query})
