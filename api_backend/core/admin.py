from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Domaine, Filiere, Niveau, Semestre, Module, Salle

admin.site.register(Domaine)
admin.site.register(Filiere)
admin.site.register(Niveau)
admin.site.register(Semestre)
admin.site.register(Module)
admin.site.register(Salle)