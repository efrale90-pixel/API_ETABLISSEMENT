from django.db import models

# Create your models here.
from django.db import models
from core.models import Module, Semestre, Salle
from accounts.models import Enseignant
from django.utils import timezone

class Cours(models.Model):
    libel = models.CharField(max_length=255)
    date = models.DateField(default=timezone.now)
    heure = models.TimeField()
    salle = models.ForeignKey(Salle, on_delete=models.SET_NULL, null=True)
    enseignant = models.ForeignKey(Enseignant, on_delete=models.SET_NULL, null=True)
    module = models.ForeignKey(Module, on_delete=models.SET_NULL, null=True)
    semestre = models.ForeignKey(Semestre, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.libel

class EmploiDuTemps(models.Model):
    cours = models.ManyToManyField(Cours)
    semaine = models.IntegerField()
    annee = models.IntegerField()

    def __str__(self):
        return f"Emploi du temps {self.annee}, semaine {self.semaine}"

class Ressource(models.Model):
    libel = models.CharField(max_length=255)
    url = models.CharField(max_length=255)
    typeRessource = models.CharField(max_length=100, choices=[('PDF', 'PDF'), ('AUTRE', 'Autre')])
    module = models.ForeignKey(Module, on_delete=models.CASCADE)

    def __str__(self):
        return self.libel

class CahierDeTexte(models.Model):
    description = models.TextField()
    file = models.FileField(upload_to='cahiers/')
    module = models.ForeignKey(Module, on_delete=models.CASCADE)

    def __str__(self):
        return self.description[:30]