from rest_framework import serializers
from .models import Cours, EmploiDuTemps, Ressource, CahierDeTexte
from core.serializers import ModuleSerializer, SemestreSerializer, SalleSerializer
from accounts.serializers import EnseignantSerializer

class CoursSerializer(serializers.ModelSerializer):
    salle = SalleSerializer(read_only=True)
    enseignant = EnseignantSerializer(read_only=True)
    module = ModuleSerializer(read_only=True)
    semestre = SemestreSerializer(read_only=True)
    class Meta:
        model = Cours
        fields = '__all__'

class EmploiDuTempsSerializer(serializers.ModelSerializer):
    cours = CoursSerializer(many=True, read_only=True)
    class Meta:
        model = EmploiDuTemps
        fields = '__all__'

class RessourceSerializer(serializers.ModelSerializer):
    module = ModuleSerializer(read_only=True)
    class Meta:
        model = Ressource
        fields = '__all__'

class CahierDeTexteSerializer(serializers.ModelSerializer):
    module = ModuleSerializer(read_only=True)
    class Meta:
        model = CahierDeTexte
        fields = '__all__'