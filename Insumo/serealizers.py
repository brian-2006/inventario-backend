from dataclasses import field
from rest_framework import serializers
from Insumo.models import Medicamento, Dm, Presentacion, Clasificaciondm,  Concentracion, Formafarmaceutica, Presentacioncomercial, Unidadmedida, Presentacioncomercialdm
from Lote.models import Laboratorio
from RecepcionTecnica.models import Proveedor

class MedicamentoSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Medicamento
        fields = '__all__'

class DmSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Dm
        fields = '__all__'

class PresentacionComercialDMSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Presentacioncomercialdm
        fields = '__all__'

class ProveedorSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Proveedor
        fields = '__all__'

class LaboratorioSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Laboratorio
        fields = '__all__'
    
class ConcentracionSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Concentracion 
        fields = '__all__'

class FormafarmaceuticaSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Formafarmaceutica
        fields = '__all__'

class PresentacionComercialSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Presentacioncomercial
        fields = '__all__'

class UnidadMedidaSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Unidadmedida
        fields = '__all__'

class PresentacionSerealizer(serializers.ModelSerializer):
    nombre = serializers.CharField(source='id_medicamento.nombregenerico')
    class Meta:
        model = Presentacion
        fields = ['concentracion', 'formulafarmaceutica', 'presentacioncomercial', 'nombre', 'unidadmedida']

class ClasificaciondmSerealizer(serializers.ModelSerializer):
    nombre = serializers.CharField(source='id_dm.nombredm')
    class Meta:
        model = Clasificaciondm
        fields = ['clasificacionriesgo', 'vidautil', 'nombre'] 
 