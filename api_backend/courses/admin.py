from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Cours, EmploiDuTemps, Ressource, CahierDeTexte

admin.site.register(Cours)
admin.site.register(EmploiDuTemps)
admin.site.register(Ressource)
admin.site.register(CahierDeTexte)