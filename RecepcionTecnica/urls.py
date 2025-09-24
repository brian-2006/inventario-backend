from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CrearInsumoView, RecepcionTecnicaViewSet

router = DefaultRouter()
router.register(r'recepcionTecnica', RecepcionTecnicaViewSet, basename='gestion-recepcion-tecnica')

urlpatterns = [
    path('registrarInsumo/', CrearInsumoView.as_view(), name = 'crear-insumo'),
    path('', include(router.urls)),
]

