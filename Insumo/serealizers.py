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
    class Meta:
        model = Presentacion
        fields = '__all__' 

class ClasificaciondmSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Clasificaciondm
        fields = '__all__' 