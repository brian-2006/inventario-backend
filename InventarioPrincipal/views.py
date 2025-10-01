from rest_framework.views import APIView
from django.shortcuts import render
from rest_framework.response import Response
from .services import InventarioPrincipalService

#se importan los servicios para manejar logica del negocio

# Create your views here.
from rest_framework import viewsets
from InventarioPrincipal.models import Tipoinventario, Inventarioprincipal
from InventarioPrincipal.serealizers import TipoinventarioSerializer, InventarioprincipalSerealizer

class TipoinventarioViewSet(viewsets.ModelViewSet):
    queryset = Tipoinventario.objects.all()
    serializer_class = TipoinventarioSerializer


class InventarioprincipalViewSet(viewsets.ModelViewSet):
    queryset = Inventarioprincipal.objects.all()
    serializer_class = InventarioprincipalSerealizer

class InventoryApiView(APIView):
    def get(self, request, nombre_tipo_inventario):
        try:
            servicio = InventarioPrincipalService(nombre_tipo_inventario)
            informacion = servicio.get_inventory_rows_json()
            
            return Response(informacion)
            
        except Exception as e:
            return Response({'error': str(e)}, status=500)