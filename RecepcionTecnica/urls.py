from django.urls import path
from .views import CrearInsumoView

urlpatterns = [
    path('registrarInsumo/', CrearInsumoView.as_view(), name = 'crear-insumo'),
]