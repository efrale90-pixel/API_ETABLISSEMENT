from rest_framework.routers import DefaultRouter
from .views import (
    RoleViewSet, UtilisateurViewSet, AdminViewSet,
    EnseignantViewSet, ApprenantViewSet, CoordinateurViewSet
)
from django.urls import path, include

router = DefaultRouter()
router.register(r'roles', RoleViewSet)
router.register(r'utilisateurs', UtilisateurViewSet)
router.register(r'admins', AdminViewSet)
router.register(r'enseignants', EnseignantViewSet)
router.register(r'apprenants', ApprenantViewSet)
router.register(r'coordinateurs', CoordinateurViewSet)

urlpatterns = [
    path('', include(router.urls)),
]