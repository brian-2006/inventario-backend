from rest_framework.views import APIView
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status

from django.db import transaction

from .serializers import RecepcionTecnicaMedicamentoResponseSerializer, RecepcionTecnicaDmResponseSerializer, CrearInsumoRequestSerealizer, RecepcionTecnicaSerializer
from .services import RecepcionTecnicaService, get_recepcion_rows, generar_reporte, generar_reporte_dispositivos_medicos
from . import selectors
from Lote.models import Lote
from Insumo.models import Medicamento, Dm, Presentacion, Clasificaciondm
from .models import Recepciontecnica


class CrearInsumoView(APIView):
    @transaction.atomic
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
                tipoIsumo=data['tipo_insumo']
            )
            # Lógica para registrar insumo y recepción técnica
            try:
                objeto = service.registrar_insumo(
                    nombreGenerico=data['nombre_generico'],
                    estadoRegistroInvima=data.get('estado_registro_invima'),
                    concentracion=data.get('concentracion'),
                    formulaFarmaceutica=data.get('formula_farmaceutica'),
                    presentacionComercial=data.get('presentacion_comercial'),
                    vidaUtil=data.get('vida_util'),
                    clasificacionRiesgo=data.get('clasificacion_riesgo'),
                    unidadMedida=data.get('unidad_medida'),
                    serie=data.get('serie'),
                    principioActivo=data.get('principio_activo'),
                    presentacionComercialDm=data.get('presentacion_comercial_dm')
                )
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

            if service.tiopoIsumo == 'medicamento':
                lote, presentacion, tipoInventario = objeto

                try:
                    instnacia = service.registrar_recepcion_tecnica(
                        factura=data.get('numero_factura'),
                        proveedor=data.get('proveedor'),
                        estadoEmbalaje=data.get('estado_embalaje'),
                        condicionTransporte=data.get('condicion_transporte'),
                        quienRealiza=data.get('quien_realiza'),
                        tipo_inventario=tipoInventario,
                        lote=lote,
                        composicion=presentacion,
                        observaciones=data.get('observaciones'),
                    )
                    response_serializer = RecepcionTecnicaMedicamentoResponseSerializer(instnacia)
                    return Response(response_serializer.data, status=status.HTTP_201_CREATED)
                except Exception as e:
                    return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

            elif service.tiopoIsumo == 'dm':
                lote, clasificacion, tipoInventario = objeto
                

                try:
                    instnacia = service.registrar_recepcion_tecnica(
                        factura=data.get('numero_factura'),
                        proveedor=data.get('proveedor'),
                        estadoEmbalaje=data.get('estado_embalaje'),
                        condicionTransporte=data.get('condicion_transporte'),
                        quienRealiza=data.get('quien_realiza'),
                        tipo_inventario=tipoInventario,
                        lote=lote,
                        composicion=clasificacion,
                        observaciones=data.get('observaciones'),
                    )
                    response_serializer = RecepcionTecnicaDmResponseSerializer(instnacia)
                    return Response(response_serializer.data, status=status.HTTP_201_CREATED)
                except Exception as e:
                    return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
                    
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class RecepcionTecnicaViewSet(viewsets.ModelViewSet):
    queryset = Recepciontecnica.objects.all()
    serializer_class = RecepcionTecnicaSerializer

class getRecepcionServiceView(APIView):
    def get(self, request, tipoActa):
        try:
            RecepcionQuerySet = selectors.get_list_recepcion(tipoActa)
            lista = get_recepcion_rows(RecepcionQuerySet, tipoActa)
            return Response(lista, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


def exportar_excel(request):
    start = request.GET.get('start')  
    end = request.GET.get('end')
    q = request.GET.get('q')

    print(f"parametros recibidos{start}, {end} y {q}")

    response = generar_reporte(start,end, q)
    return response  

def exportar_excel_dispositivos_medicos(request):
    start = request.GET.get('start')  
    end = request.GET.get('end')
    q = request.GET.get('q')

    print(f"parametros recibidos{start}, {end} y {q}")

    response = generar_reporte_dispositivos_medicos(start,end, q)
    return response



