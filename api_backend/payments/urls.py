from rest_framework.routers import DefaultRouter
from .views import (
    TransactionViewSet, PaiementViewSet, InscriptionViewSet,
    DocumentViewSet, EvaluationViewSet
)
from django.urls import path, include

router = DefaultRouter()
router.register(r'transactions', TransactionViewSet)
router.register(r'paiements', PaiementViewSet)
router.register(r'inscriptions', InscriptionViewSet)
router.register(r'documents', DocumentViewSet)
router.register(r'evaluations', EvaluationViewSet)

urlpatterns = [
    path('', include(router.urls)),
]