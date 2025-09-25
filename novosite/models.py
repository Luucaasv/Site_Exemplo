from django.db import models

class carros(models.Model):
    modelo = models.CharField(max_length=100)
    marca = models.CharField(max_length=50)
    ano = models.IntegerField()

