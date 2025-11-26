from django.db import models

class Marca(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Modelo(models.Model):
    marca = models.ForeignKey(Marca, on_delete=models.CASCADE, related_name='modelos')
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.marca.nombre} {self.nombre}"

class Auto(models.Model):
    modelo = models.ForeignKey(Modelo, on_delete=models.CASCADE, related_name='autos')
    año = models.PositiveIntegerField()
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return f"{self.modelo} ({self.año})"
