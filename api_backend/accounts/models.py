from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager

class Role(models.Model):
    label = models.CharField(max_length=255, unique=True)
    roleName = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.label

class UtilisateurManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("L'email est obligatoire")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)

class Utilisateur(AbstractBaseUser, PermissionsMixin):
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)
    nom = models.CharField(max_length=255)
    prenom = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    telephone = models.IntegerField(max_length=10, blank=True, null=True)
    adresse = models.CharField(max_length=255, blank=True, null=True)
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['nom', 'prenom']

    objects = UtilisateurManager()

    def __str__(self):
        return f"{self.nom} {self.prenom} ({self.email})"

class Admin(models.Model):
    utilisateur = models.OneToOneField(Utilisateur, on_delete=models.CASCADE, related_name='admin_profile')
    # Méthodes spécifiques: génèreListeUtilisateurs, etc.

class Enseignant(models.Model):
    utilisateur = models.OneToOneField(Utilisateur, on_delete=models.CASCADE, related_name='enseignant_profile')
    domaines = models.ManyToManyField('core.Domaine')
    typeEnseignant = models.CharField(max_length=255, choices=[('VACATAIRE', 'Vacataire'), ('TITULAIRE', 'Titulaire')])

class Apprenant(models.Model):
    utilisateur = models.OneToOneField(Utilisateur, on_delete=models.CASCADE, related_name='apprenant_profile')
    matricule = models.CharField(max_length=20, unique=True)
    genre = models.CharField(max_length=10)
    dateNaissance = models.DateField()
    lieuNaissance = models.CharField(max_length=255)
    email = models.EmailField()
    telephone = models.CharField(max_length=30)
    adresse = models.CharField(max_length=255)
    filiere = models.ForeignKey('core.Filiere', on_delete=models.SET_NULL, null=True, blank=True)
    niveau = models.ForeignKey('core.Niveau', on_delete=models.SET_NULL, null=True, blank=True)
    inscription = models.ForeignKey(
    'payments.Inscription',
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name='apprenant_unique'
)

    def __str__(self):
        return f"{self.utilisateur.nom} {self.utilisateur.prenom} ({self.matricule})"

class Coordinateur(models.Model):
    utilisateur = models.OneToOneField(Utilisateur, on_delete=models.CASCADE, related_name='coordinateur_profile')
    domaines = models.ManyToManyField('core.Domaine')