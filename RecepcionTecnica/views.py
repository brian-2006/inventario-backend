from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from django.db import transaction

from .serializers import RecepcionTecnicaMedicamentoResponseSerializer, RecepcionTecnicaDmResponseSerializer, CrearInsumoRequestSerealizer
from .services import RecepcionTecnicaService
from Common.models import Lote
from Insumo.models import Medicamento, Dm, Presentacion, Clasificaciondm
from .models import Recepciontecnica

#@transaction.atomic
class CrearInsumoView(APIView):
    def post(self, request):
        serializer = CrearInsumoRequestSerealizer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data

            # Aquí iría la lógica para crear insumo, lote, presentación/clasificación y recepción técnica
            # Ejemplo simplificado:
            service = RecepcionTecnicaService(
                lote=data['numero_lote'],
                fechaVencimiento=data['fecha_vencimiento'],
                registroInvima=data.get('registro_invima'),
                fechaVencimietnoInvima=data.get('fecha_vencimiento_invima', None),
                cantidad=data['cantidad'],
                precioUnitario=data['precio_unitario'],
                fabricante=data['fabricante'],
                id_insumo=data['id_insumo'],
                nombreInventario=data['nombre_inventario'],
                id_usuario=data['id_usuario'],
                tipoIsumo=data['tipo_insumo']
            )
            # Lógica para registrar insumo y recepción técnica
            objeto = service.registrar_insumo(
                nombreGenerico=data['nombre_generico'],
                estadoRegistroInvima=data.get('estado_registro_invima'),
                concentracion=data.get('concentracion'),
                formulaFarmaceutica=data.get('formula_farmaceutica'),
                presentacionComercial=data.get('presentacion_comercial'),
                vidaUtil=data.get('vida_util'),
                clasificacionRiesgo=data.get('clasificacion_riesgo')
            )

            if service.tiopoIsumo == 'medicamento':
                lote, presentacion = objeto
                
                # Obtener el ID del inventario
                from . import selectors
                idinventory = selectors.get_id_tipo_inventario_principal(data['nombre_inventario'])
                inventory = selectors.get_inventory(service.nombreInventario, idinventory)

                instnacia = service.registrar_recepcion_tecnica(
                    fecha = data.get('fecha'),
                    hora = data.get('hora'),
                    factura= data.get('numero_factura'),
                    proveedor= data.get('proveedor'),
                    estadoEmbalaje=data.get('estado_embalaje'),
                    condicionTransporte=data.get('condicion_transporte'),
                    quienRealiza=data.get('quien_realiza'),
                    lote= lote,
                    composicion= presentacion,
                    observaciones=data.get('observaciones'),
                    inventory_id=inventory.id
                )
                try:

                    response_serializer = RecepcionTecnicaMedicamentoResponseSerializer(instnacia)
                    return Response(response_serializer.data, status=status.HTTP_201_CREATED)
                except Exception as e:
                    return Response({"error": str(e)}, status=500)
                
            elif service.tiopoIsumo == 'dm':
                lote, clasificaion = objeto
                
                # Obtener el ID del inventario
                from . import selectors
                idinventory = selectors.get_id_tipo_inventario_principal(data['nombre_inventario'])
                inventory = selectors.get_inventory(service.nombreInventario, idinventory)

                instnacia = service.registrar_recepcion_tecnica(
                    fecha = data.get('fecha'),
                    hora = data.get('hora'),
                    factura= data.get('numero_factura'),
                    proveedor= data.get('proveedor'),
                    estadoEmbalaje=data.get('estado_embalaje'),
                    condicionTransporte=data.get('condicion_transporte'),
                    quienRealiza=data.get('quien_realiza'),
                    lote= lote,
                    composicion= clasificaion,
                    observaciones=data.get('observaciones'),
                    inventory_id=inventory.id
                )
                try:

                    response_serializer = RecepcionTecnicaDmResponseSerializer(instnacia)
                    return Response(response_serializer.data, status=status.HTTP_201_CREATED)
                
                except Exception as e:
                    return Response({"error": str(e)}, status=500)
                    
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
