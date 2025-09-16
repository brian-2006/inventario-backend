from rest_framework import serializers
from .models import Recepciontecnica

#importar demas serealizer que se usaran
from Common.serealizers import LoteSerealizer, InventarioprincipalSerealizer
from Insumo.serealizers import MedicamentoSerealizer, DmSerealizer, PresentacionSerealizer, ClasificaciondmSerealizer

from Common.models import Lote, Inventarioprincipal

class RecepcionTecnicaSerealizer(serializers.ModelSerializer):
    class Meta:
        model = Recepciontecnica
        fields = '__all__'



#serealizer de entrada
class RegistrarInsumoEntradaSerealizer(serializers.ModelSerializer):
    pass


#serealizer de salida
class RegistrarInsumoSalidaSerealizer(serializers.ModelSerializer):
    recepcion_tecnica = RecepcionTecnicaSerealizer(),
    lote = LoteSerealizer(),
    medicamento = MedicamentoSerealizer(),
    dm = DmSerealizer(),
    presentacion = PresentacionSerealizer()
    clasificacion = ClasificaciondmSerealizer()

