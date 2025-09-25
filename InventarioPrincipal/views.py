from django.shortcuts import render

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