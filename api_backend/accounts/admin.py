from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Role, Utilisateur, Admin, Enseignant, Apprenant, Coordinateur

admin.site.register(Role)
admin.site.register(Utilisateur)
admin.site.register(Admin)
admin.site.register(Enseignant)
admin.site.register(Apprenant)
admin.site.register(Coordinateur)