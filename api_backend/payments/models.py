from django.db import models

# Create your models here.
from django.db import models
from core.models import Filiere, Niveau
from accounts.models import Apprenant

class Transaction(models.Model):
    libel = models.CharField(max_length=255)
    montant = models.FloatField()
    modeTransaction = models.CharField(max_length=50)
    statusTransaction = models.CharField(max_length=50)
    dateTransaction = models.DateTimeField(auto_now_add=True)
    effectueTransaction = models.BooleanField(default=False)
    apprenant = models.ForeignKey(Apprenant, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.libel

class Paiement(models.Model):
    libel = models.CharField(max_length=255)
    montant = models.FloatField()
    typePaiement = models.CharField(max_length=50)
    status = models.BooleanField(default=False)
    transaction = models.ForeignKey(Transaction, on_delete=models.CASCADE)
    apprenant = models.ForeignKey(Apprenant, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.libel

class Inscription(models.Model):
    libel = models.CharField(max_length=255)
    status = models.CharField(max_length=50, default='EN_ATTENTE')
    apprenant = models.ForeignKey(
    Apprenant,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name='inscriptions'
)

    filiere = models.ForeignKey(Filiere, on_delete=models.SET_NULL, null=True, blank=True)
    niveau = models.ForeignKey(Niveau, on_delete=models.SET_NULL, null=True, blank=True)
    date_inscription = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.libel

class Document(models.Model):
    libel = models.CharField(max_length=255)
    fichier = models.FileField(upload_to='documents/')
    paiement = models.ForeignKey(Paiement, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.libel

class Evaluation(models.Model):
    libel = models.CharField(max_length=255)
    typeEvaluation = models.CharField(max_length=50, choices=[('DEVOIR', 'Devoir'), ('EXAMEN', 'Examen')])
    date = models.DateField()
    valeur = models.FloatField()
    apprenant = models.ForeignKey(Apprenant, on_delete=models.CASCADE)
    module = models.ForeignKey('core.Module', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.libel