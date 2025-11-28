from django.urls import path
from .views import (
    HomeView, AboutView, PrincipalListView, PrincipalDetailView,
    PrincipalCreateView, PrincipalUpdateView, PrincipalDeleteView,
    staff_only_view
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('about/', AboutView.as_view(), name='about'),

    path('principal/', PrincipalListView.as_view(), name='principal_list'),
    path('principal/<int:pk>/', PrincipalDetailView.as_view(), name='principal_detail'),
    path('principal/nuevo/', PrincipalCreateView.as_view(), name='principal_create'),
    path('principal/editar/<int:pk>/', PrincipalUpdateView.as_view(), name='principal_update'),
    path('principal/borrar/<int:pk>/', PrincipalDeleteView.as_view(), name='principal_delete'),

    path('staff/', staff_only_view, name='staff_only'),
]
