from django.db import models

# Create your models here.
from django.db import models

class Domaine(models.Model):
    libel = models.CharField(max_length=255)
    experience = models.IntegerField()

    def __str__(self):
        return self.libel

class Filiere(models.Model):
    libel = models.CharField(max_length=255)
    diplome = models.CharField(max_length=255)

    def __str__(self):
        return self.libel

class Niveau(models.Model):
    libel = models.CharField(max_length=255)
    value = models.IntegerField()
    classe = models.BooleanField(default=False)

    def __str__(self):
        return self.libel

class Semestre(models.Model):
    libel = models.CharField(max_length=255)
    date_debut = models.DateField()
    date_fin = models.DateField()

    def __str__(self):
        return self.libel

class Module(models.Model):  # UE_Module dans diagramme
    libel = models.CharField(max_length=255)
    sigle = models.CharField(max_length=255)

    def __str__(self):
        return self.libel

class Salle(models.Model):
    libel = models.CharField(max_length=255)
    value = models.CharField(max_length=255)

    def __str__(self):
        return self.libel