from django.shortcuts import render

from rest_framework import viewsets
from Insumo.models import Medicamento, Dm, Presentacion, Clasificaciondm, Concentracion, Formafarmaceutica,Presentacioncomercial, Unidadmedida, Presentacioncomercialdm
from Insumo.serealizers import MedicamentoSerealizer, DmSerealizer, PresentacionSerealizer, ClasificaciondmSerealizer, ProveedorSerealizer, LaboratorioSerealizer, PresentacionComercialDMSerealizer
from Insumo.serealizers import ConcentracionSerealizer, PresentacionComercialSerealizer, FormafarmaceuticaSerealizer, UnidadMedidaSerealizer
from Lote.models import Laboratorio
from RecepcionTecnica.models import Proveedor

class MedicamentoViewSet(viewsets.ModelViewSet):
    queryset = Medicamento.objects.all()
    serializer_class = MedicamentoSerealizer

class DmViewSet(viewsets.ModelViewSet):
    queryset = Dm.objects.all()
    serializer_class = DmSerealizer

class PresentacionComercialDMViewSet(viewsets.ModelViewSet):
    queryset = Presentacioncomercialdm.objects.all()
    serializer_class = PresentacionComercialDMSerealizer

class PresentacionViewSet(viewsets.ModelViewSet):
    queryset = Presentacion.objects.all()
    serializer_class = PresentacionSerealizer

class ClasificaciondmViewSet(viewsets.ModelViewSet):
    queryset = Clasificaciondm.objects.all()
    serializer_class = ClasificaciondmSerealizer

class ProveedorViewSet(viewsets.ModelViewSet):
    queryset = Proveedor.objects.all()
    serializer_class = ProveedorSerealizer

class LaboratorioViewSet(viewsets.ModelViewSet):
    queryset = Laboratorio.objects.all()
    serializer_class = LaboratorioSerealizer

class ConcentracionViewSet(viewsets.ModelViewSet):
    queryset = Concentracion.objects.all()
    serializer_class = ConcentracionSerealizer

class FormafarmaceuticaViewSet(viewsets.ModelViewSet):
    queryset = Formafarmaceutica.objects.all()
    serializer_class = FormafarmaceuticaSerealizer

class UnidadMedidaViewSet(viewsets.ModelViewSet):
    queryset = Unidadmedida.objects.all()
    serializer_class = UnidadMedidaSerealizer

class PresentacionComercialViewSet(viewsets.ModelViewSet):
    queryset = Presentacioncomercial.objects.all()
    serializer_class = PresentacionComercialSerealizer