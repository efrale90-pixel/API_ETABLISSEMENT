from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, permissions, filters
from .models import Cours, EmploiDuTemps, Ressource, CahierDeTexte
from .serializers import (
    CoursSerializer, EmploiDuTempsSerializer, RessourceSerializer, CahierDeTexteSerializer
)

class CoursViewSet(viewsets.ModelViewSet):
    queryset = Cours.objects.all()
    serializer_class = CoursSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['libel']
    ordering_fields = ['libel', 'date']

class EmploiDuTempsViewSet(viewsets.ModelViewSet):
    queryset = EmploiDuTemps.objects.all()
    serializer_class = EmploiDuTempsSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['annee']
    ordering_fields = ['annee', 'semaine']

class RessourceViewSet(viewsets.ModelViewSet):
    queryset = Ressource.objects.all()
    serializer_class = RessourceSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['libel', 'typeRessource']
    ordering_fields = ['libel']

class CahierDeTexteViewSet(viewsets.ModelViewSet):
    queryset = CahierDeTexte.objects.all()
    serializer_class = CahierDeTexteSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['description']
    ordering_fields = ['id']