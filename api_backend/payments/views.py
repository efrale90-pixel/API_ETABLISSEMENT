from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, permissions, filters
from .models import Transaction, Paiement, Inscription, Document, Evaluation
from .serializers import (
    TransactionSerializer, PaiementSerializer, InscriptionSerializer,
    DocumentSerializer, EvaluationSerializer
)

class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['libel', 'modeTransaction', 'statusTransaction']
    ordering_fields = ['libel', 'dateTransaction']

class PaiementViewSet(viewsets.ModelViewSet):
    queryset = Paiement.objects.all()
    serializer_class = PaiementSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['libel', 'typePaiement']
    ordering_fields = ['libel', 'montant']

class InscriptionViewSet(viewsets.ModelViewSet):
    queryset = Inscription.objects.all()
    serializer_class = InscriptionSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['libel', 'status']
    ordering_fields = ['libel', 'date_inscription']

class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['libel']
    ordering_fields = ['libel']

class EvaluationViewSet(viewsets.ModelViewSet):
    queryset = Evaluation.objects.all()
    serializer_class = EvaluationSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['libel', 'typeEvaluation']
    ordering_fields = ['libel', 'date']