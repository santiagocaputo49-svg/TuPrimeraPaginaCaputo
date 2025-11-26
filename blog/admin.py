from django.contrib import admin
from .models import Marca, Modelo, Auto

admin.site.register(Marca)
admin.site.register(Modelo)
admin.site.register(Auto)
