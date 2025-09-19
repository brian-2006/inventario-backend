from rest_framework import serializers
from Insumo.models import Medicamento, Dm, Presentacion, Clasificaciondm


class MedicamentoSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Medicamento
        fields = '__all__'

class DmSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Dm
        fields = '__all__'

class PresentacionSerealizer(serializers.ModelSerializer):
    nombre = serializers.CharField(source='id_medicamento.nombregenerico')
    class Meta:
        model = Presentacion
        fields = ['concentracion', 'formulafarmaceutica', 'presentacioncomercial', 'nombre']

class ClasificaciondmSerealizer(serializers.ModelSerializer):
    nombre = serializers.CharField(source='id_dm.nombredm')
    class Meta:
        model = Clasificaciondm
        fields = ['clasificacionriesgo', 'vidautil', 'nombre'] 