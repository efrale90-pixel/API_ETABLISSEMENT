from rest_framework.routers import DefaultRouter
from .views import (
    CoursViewSet, EmploiDuTempsViewSet, RessourceViewSet, CahierDeTexteViewSet
)
from django.urls import path, include

router = DefaultRouter()
router.register(r'cours', CoursViewSet)
router.register(r'emplois-du-temps', EmploiDuTempsViewSet)
router.register(r'ressources', RessourceViewSet)
router.register(r'cahiers-de-texte', CahierDeTexteViewSet)

urlpatterns = [
    path('', include(router.urls)),
]