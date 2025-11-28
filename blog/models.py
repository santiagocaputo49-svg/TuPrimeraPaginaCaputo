from django.db import models
from django.contrib.auth.models import User

class Principal(models.Model):
    modelo = models.CharField(max_length=100)
    fabricante = models.CharField(max_length=100)
    año = models.IntegerField()
    imagen = models.ImageField(upload_to='principal_images/')
    creado_por = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo
