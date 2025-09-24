from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from InventarioPrincipal.models import Tipoinventario
from InventarioPrincipal.serealizers import TipoinventarioSerializer

class TipoinventarioViewSet(viewsets.ModelViewSet):
    queryset = Tipoinventario.objects.all()
    serializer_class = TipoinventarioSerializer
