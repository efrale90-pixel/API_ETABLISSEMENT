from rest_framework.routers import DefaultRouter
from .views import (
    DomaineViewSet, FiliereViewSet, NiveauViewSet,
    SemestreViewSet, ModuleViewSet, SalleViewSet
)
from django.urls import path, include

router = DefaultRouter()
router.register(r'domaines', DomaineViewSet)
router.register(r'filieres', FiliereViewSet)
router.register(r'niveaux', NiveauViewSet)
router.register(r'semestres', SemestreViewSet)
router.register(r'modules', ModuleViewSet)
router.register(r'salles', SalleViewSet)

urlpatterns = [
    path('', include(router.urls)),
]