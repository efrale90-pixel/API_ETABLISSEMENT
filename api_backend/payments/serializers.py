from rest_framework import serializers
from .models import Transaction, Paiement, Inscription, Document, Evaluation
from accounts.serializers import ApprenantSerializer
from core.serializers import FiliereSerializer, NiveauSerializer, ModuleSerializer

class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = '__all__'

class PaiementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paiement
        fields = '__all__'

class InscriptionSerializer(serializers.ModelSerializer):
    filiere = FiliereSerializer(read_only=True)
    niveau = NiveauSerializer(read_only=True)
    apprenant = ApprenantSerializer(read_only=True)
    class Meta:
        model = Inscription
        fields = '__all__'

class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = '__all__'

class EvaluationSerializer(serializers.ModelSerializer):
    apprenant = ApprenantSerializer(read_only=True)
    module = ModuleSerializer(read_only=True)
    class Meta:
        model = Evaluation
        fields = '__all__'