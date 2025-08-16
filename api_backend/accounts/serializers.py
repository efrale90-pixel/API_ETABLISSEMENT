from rest_framework import serializers
from .models import Role, Utilisateur, Admin, Enseignant, Apprenant, Coordinateur
from core.serializers import DomaineSerializer, FiliereSerializer, NiveauSerializer

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = '__all__'

class UtilisateurSerializer(serializers.ModelSerializer):
    role = RoleSerializer(read_only=True)
    role_id = serializers.PrimaryKeyRelatedField(
        queryset=Role.objects.all(), source='role', write_only=True
    )

    class Meta:
        model = Utilisateur
        fields = ['id', 'photo', 'nom', 'prenom', 'email', 'telephone', 'adresse', 'role', 'role_id', 'is_active']

class AdminSerializer(serializers.ModelSerializer):
    utilisateur = UtilisateurSerializer()
    class Meta:
        model = Admin
        fields = ['id', 'utilisateur']

class EnseignantSerializer(serializers.ModelSerializer):
    utilisateur = UtilisateurSerializer()
    domaines = DomaineSerializer(many=True, read_only=True)
    domaines_ids = serializers.PrimaryKeyRelatedField(
        queryset = DomaineSerializer.Meta.model.objects.all(), source='domaines', write_only=True, many=True)
    class Meta:
        model = Enseignant
        fields = ['id', 'utilisateur', 'typeEnseignant', 'domaines', 'domaines_ids']

class ApprenantSerializer(serializers.ModelSerializer):
    utilisateur = UtilisateurSerializer()
    filiere = FiliereSerializer(read_only=True)
    niveau = NiveauSerializer(read_only=True)
    class Meta:
        model = Apprenant
        fields = ['id', 'utilisateur', 'matricule', 'genre', 'dateNaissance', 'lieuNaissance',
                  'email', 'telephone', 'adresse', 'filiere', 'niveau', 'inscription']

class CoordinateurSerializer(serializers.ModelSerializer):
    utilisateur = UtilisateurSerializer()
    domaines = DomaineSerializer(many=True, read_only=True)
    domaines_ids = serializers.PrimaryKeyRelatedField(
        queryset = DomaineSerializer.Meta.model.objects.all(), source='domaines', write_only=True, many=True)
    class Meta:
        model = Coordinateur
        fields = ['id', 'utilisateur', 'domaines', 'domaines_ids']