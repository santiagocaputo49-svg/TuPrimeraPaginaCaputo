from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('marcas/nuevo/', views.marca_create, name='marca_create'),
    path('modelos/nuevo/', views.modelo_create, name='modelo_create'),
    path('autos/nuevo/', views.auto_create, name='auto_create'),
    path('autos/', views.auto_list, name='auto_list'),
]
