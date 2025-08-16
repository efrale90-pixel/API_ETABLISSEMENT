from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, permissions, filters
from .models import Role, Utilisateur, Admin, Enseignant, Apprenant, Coordinateur
from .serializers import (
    RoleSerializer, UtilisateurSerializer,
    AdminSerializer, EnseignantSerializer, ApprenantSerializer, CoordinateurSerializer
)
from .permissions import IsAdmin, IsEnseignant, IsApprenant, IsCoordinateur

class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [permissions.IsAdminUser]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['label', 'roleName']
    ordering_fields = ['label', 'roleName']

class UtilisateurViewSet(viewsets.ModelViewSet):
    queryset = Utilisateur.objects.all()
    serializer_class = UtilisateurSerializer
    permission_classes = [IsAdmin | permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nom', 'prenom', 'email', 'telephone']
    ordering_fields = ['nom', 'prenom']

class AdminViewSet(viewsets.ModelViewSet):
    queryset = Admin.objects.all()
    serializer_class = AdminSerializer
    permission_classes = [IsAdmin]

class EnseignantViewSet(viewsets.ModelViewSet):
    queryset = Enseignant.objects.all()
    serializer_class = EnseignantSerializer
    permission_classes = [IsAdmin | IsEnseignant]

class ApprenantViewSet(viewsets.ModelViewSet):
    queryset = Apprenant.objects.all()
    serializer_class = ApprenantSerializer
    permission_classes = [IsAdmin | IsApprenant]

class CoordinateurViewSet(viewsets.ModelViewSet):
    queryset = Coordinateur.objects.all()
    serializer_class = CoordinateurSerializer
    permission_classes = [IsAdmin | IsCoordinateur]