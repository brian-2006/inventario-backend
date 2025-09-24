from django.shortcuts import render

from rest_framework import viewsets
from Insumo.models import Medicamento, Dm, Presentacion, Clasificaciondm
from Insumo.serealizers import MedicamentoSerealizer, DmSerealizer, PresentacionSerealizer, ClasificaciondmSerealizer

class MedicamentoViewSet(viewsets.ModelViewSet):
    queryset = Medicamento.objects.all()
    serializer_class = MedicamentoSerealizer

class DmViewSet(viewsets.ModelViewSet):
    queryset = Dm.objects.all()
    serializer_class = DmSerealizer

class PresentacionViewSet(viewsets.ModelViewSet):
    queryset = Presentacion.objects.all()
    serializer_class = PresentacionSerealizer

class ClasificaciondmViewSet(viewsets.ModelViewSet):
    queryset = Clasificaciondm.objects.all()
    serializer_class = ClasificaciondmSerealizer