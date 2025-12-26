from rest_framework import serializers
from .models import Recepciontecnica

#importar demas serealizer que se usaran
from Lote.serealizers import LoteSerealizer
from Insumo.serealizers import MedicamentoSerealizer, DmSerealizer, PresentacionSerealizer, ClasificaciondmSerealizer
from InventarioPrincipal.serealizers import InventarioprincipalSerealizer

from Lote.models import Lote
from InventarioPrincipal.models import Inventarioprincipal


#serealizer de entrada
from rest_framework import serializers
from Lote.models import Lote
from Insumo.models import Medicamento, Dm, Presentacion, Clasificaciondm
from .models import Recepciontecnica


#serealiz
class CrearInsumoRequestSerealizer(serializers.Serializer):
    # Datos de insumo
    tipo_insumo = serializers.ChoiceField(choices=['medicamento', 'dm'] )
    id_insumo = serializers.IntegerField(required=True)
    nombre_generico = serializers.CharField(required=True)
    principio_activo = serializers.CharField(required=False, allow_blank=True)
    estado_registro_invima = serializers.CharField(required=False, allow_blank=True)
    concentracion = serializers.CharField(required=False, allow_blank=True)
    formula_farmaceutica = serializers.CharField(required=False, allow_blank=True)
    presentacion_comercial = serializers.CharField(required=False, allow_blank=True)
    presentacion_comercial_dm = serializers.CharField(required=False, allow_blank=True)
    unidad_medida = serializers.CharField(required=False, allow_blank=True )
    vida_util = serializers.CharField(required=False, allow_blank=True)
    clasificacion_riesgo = serializers.CharField(required=False, allow_blank=True)
    serie = serializers.CharField(required=False, allow_blank=True)

    # Datos de lote
    numero_lote = serializers.CharField(required=True)
    cantidad = serializers.IntegerField(required=True)
    fecha_vencimiento = serializers.DateField(required=True)
    precio_unitario = serializers.DecimalField(max_digits=10, decimal_places=2)
    fabricante = serializers.IntegerField(required=True)
    registro_invima = serializers.CharField(required=False, allow_blank=True)
    fecha_vencimiento_invima = serializers.DateField(required=False, allow_null=True)

    # Datos de recepción técnica
    numero_factura = serializers.CharField(required=True)
    proveedor = serializers.IntegerField(required=True)
    estado_embalaje = serializers.CharField(required=True)
    condicion_transporte = serializers.CharField(required=True)
    quien_realiza = serializers.IntegerField(required=True)
    observaciones = serializers.CharField(required=False, allow_blank=True)
    nombre_inventario = serializers.CharField(required=True)


class RecepcionTecnicaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recepciontecnica
        fields = [ 'numerofactura', 'proveedor', 'estadoembalaje', 'condiciontransporte', 'quienrealiza', 'observaciones']


#serealizer de salida
class RecepcionTecnicaMedicamentoResponseSerializer(serializers.Serializer):
    lote = LoteSerealizer()
    presentacion = PresentacionSerealizer() 
    recepcion = RecepcionTecnicaSerializer()

    # clasificacion = ClasificaciondmSerealizer(required=False)
    
   
class RecepcionTecnicaDmResponseSerializer(serializers.Serializer):
    lote = LoteSerealizer()
    clasificacion  = ClasificaciondmSerealizer()
    recepcion = RecepcionTecnicaSerializer()

class RecepcionTecnicaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recepciontecnica
        fields = '__all__'